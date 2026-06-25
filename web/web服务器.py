from flask import Flask, render_template, request, jsonify
from coze import search_job, search_job_recommendation, search_interview, search_interview_answer
import PyPDF2
from io import BytesIO
from coze import search_guide



app = Flask(__name__)



@app.route('/')
def index():
    return render_template('index.html')



@app.route("/api/resume", methods=["POST"])
def api_resume():
    try:
        if 'file' not in request.files:
            return jsonify({"data": {}, "msg": "未选择文件"})

        file = request.files['file']
        if file.filename == '':
            return jsonify({"data": {}, "msg": "文件名为空"})

        job_name = request.form.get("job_name", "")
        work_time = request.form.get("work_time", "")

        pdf_content = ""
        try:
            reader = PyPDF2.PdfReader(BytesIO(file.read()))
            for page in reader.pages:
                pdf_content += page.extract_text() or ""
        except Exception as e:
            return jsonify({"data": {}, "msg": "PDF解析失败：" + str(e)})

        text = search_job(pdf_content, job_name, work_time)
        # 统一包装成对象，前端 jsonData.data.output 正常读取
        return jsonify({
            "data": {
                "output": text
            },
            "msg": ""
        })
    except Exception as e:
        return jsonify({"data": {}, "msg": str(e)})



@app.route("/api/job", methods=["POST"])
def api_job():
    try:
        #print(222222222)
        data = request.get_json()
        #print(data)
        res_data = search_job_recommendation(
            address=data.get("address", ""),
            compNature=data.get("compNature", ""),
            companyName=data.get("companyName", ""),
            eduLevel=data.get("eduLevel", ""),
            jobName=data.get("jobName", ""),
            salaryCap=data.get("salaryCap", ""),
            salaryFloor=data.get("salaryFloor", ""),
            salaryKind=data.get("salaryKind", ""),
            workExperience=data.get("workExperience", "")

        )
        print(res_data)
        #print(11111)
        return jsonify({"data": res_data, "msg": ""})
    except Exception as e:
        print("接口内部异常详情：", str(e))  # 新增打印错误
        return jsonify({"data": "", "msg": str(e)})



@app.route("/api/interview", methods=["POST"])
def api_interview():
    try:
        if request.files:
            # 上传简历PDF，调用工作流一 search_interview
            if 'file' not in request.files:
                return jsonify({"data": {}, "msg": "未选择文件"})

            file = request.files['file']
            if file.filename == '':
                return jsonify({"data": {}, "msg": "文件名为空"})

            job_name = request.form.get("job_name", "")
            work_time = request.form.get("work_time", "")

            pdf_content = ""
            try:
                reader = PyPDF2.PdfReader(BytesIO(file.read()))
                for page in reader.pages:
                    pdf_content += page.extract_text() or ""
            except Exception as e:
                return jsonify({"data": {}, "msg": "PDF解析失败：" + str(e)})

            res_data = search_interview(pdf_content, job_name, work_time)
            return jsonify({"data": res_data, "msg": ""})
        else:
            # 提交面试答案，调用工作流二 search_interview_answer
            data = request.get_json()
            content = data.get("input", "")
            res_data = search_interview_answer(content, "", "")
            return jsonify({"data": res_data, "msg": ""})
    except Exception as e:
        return jsonify({"data": {}, "msg": str(e)})

@app.route("/api/guide", methods=["POST"])
def api_guide():
    try:
        data = request.get_json()
        content = data.get("input", "")
        job_name = data.get("job_name", "")
        work_time = data.get("work_time", "")
        res_data = search_guide(content, job_name, work_time)
        return jsonify({"data": res_data, "msg": ""})
    except Exception as e:
        return jsonify({"data": {}, "msg": str(e)})


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)