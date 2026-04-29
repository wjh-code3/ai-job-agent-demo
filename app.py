from flask import Flask, render_template, request

app = Flask(__name__)

def fake_github_analysis(repo_url):
    return f"""
【AI 项目分析结果】

仓库链接：
{repo_url}

1. 技术栈分析
- Python
- Flask
- REST API
- Bootstrap

2. Agent Workflow
- Repository Parsing Agent
- JD Analysis Agent
- Resume Optimization Agent
- ATS Evaluation Agent

3. 项目亮点
- 多阶段 Prompt Pipeline
- 自动化项目分析
- AI 简历优化
- GitHub 仓库解析

4. 面试可能问题
- 如何设计 Agent Workflow？
- 如何实现 ATS 匹配？
- Prompt Engineering 如何优化？
"""

def fake_resume_optimization(jd_text, resume_text):
    return f"""
【AI 简历优化结果】

ATS 匹配评分：
82 / 100

技能缺口分析：
- 缺少 REST API 项目描述
- 缺少 AI Agent 关键词
- 建议增加 GitHub 项目经验

推荐关键词：
- AI Agent
- Workflow
- Prompt Engineering
- RAG
- Tool Calling

优化建议：
1. 强调自动化流程
2. 增加项目量化结果
3. 突出 Agent Pipeline 设计

优化后项目描述：

基于 Flask 与 LLM Workflow 设计了 AI 求职辅助 Agent，
实现 GitHub 项目分析、JD 匹配与 ATS 简历优化，
支持多阶段 Prompt Pipeline 与自动化文本生成流程。
"""

@app.route("/", methods=["GET", "POST"])
def index():
    github_result = ""
    resume_result = ""

    if request.method == "POST":
        github_url = request.form.get("github_url")
        jd_text = request.form.get("jd_text")
        resume_text = request.form.get("resume_text")

        if github_url:
            github_result = fake_github_analysis(github_url)

        if jd_text and resume_text:
            resume_result = fake_resume_optimization(jd_text, resume_text)

    return render_template(
        "index.html",
        github_result=github_result,
        resume_result=resume_result
    )

if __name__ == "__main__":
    app.run(debug=True)