from typing import Sequence


def tokenize_ngrams(text: str, n: int = 2) -> set[str]:
    """将文本分词为 n-gram 字符集合（默认 bigram）"""
    text = text.strip()
    return {text[i:i+n] for i in range(len(text) - n + 1)}


def ngram_score(query: str, document: str) -> float:
    """计算 query 与 document 的 n-gram 重合度（Jaccard 相似度）"""
    q_ngrams = tokenize_ngrams(query)
    d_ngrams = tokenize_ngrams(document)
    if not q_ngrams or not d_ngrams:
        return 0.0
    intersection = q_ngrams & d_ngrams
    union = q_ngrams | d_ngrams
    return len(intersection) / len(union)


def hybrid_rerank(
    query: str,
    hits: list[dict],
    vector_weight: float = 0.6,
    ngram_weight: float = 0.4,
) -> list[dict]:
    """
    混合重排序：向量相似度 + n-gram 重叠度

    参数:
        hits: ChromaDB 原始结果（含 score 字段，越小越相似）
        vector_weight: 向量分数权重
        ngram_weight: n-gram 分数权重

    返回:
        按综合分数降序排列的结果
    """
    for hit in hits:
        vector_sim = 1.0 / (1.0 + hit["score"])
        ngram_sim = ngram_score(query, hit["content"])
        hit["vector_score"] = round(vector_sim, 4)
        hit["ngram_score"] = round(ngram_sim, 4)
        hit["final_score"] = round(
            vector_weight * vector_sim + ngram_weight * ngram_sim, 4
        )

    hits.sort(key=lambda x: x["final_score"], reverse=True)
    return hits
