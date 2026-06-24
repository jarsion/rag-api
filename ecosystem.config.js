module.exports = {
  apps: [{
    name: "rag-api",
    script: "run.py",
    cwd: "/root/rag-api",
    interpreter: "python3",
    max_memory_restart: "500M",
    log_date_format: "YYYY-MM-DD HH:mm:ss Z",
    error_file: "/root/rag-api/logs/error.log",
    out_file: "/root/rag-api/logs/out.log",
    merge_logs: true,
  }]
};
