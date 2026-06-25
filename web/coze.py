import requests
import json
import gzip
import io

# 简历分析工作流
def search_job(content, job_name, work_time):
    person_access_token = "pat_qmViHJyLVbCEKbLJFDwByksk5jOXRugsxaX2v8DJKMlMPnsunBch1ftr3IeLD1rP"
    workflow_id = "7647337489149575183"
    headers = {
        "Authorization": f"Bearer {person_access_token}",
        "Content-Type": "application/json",
        "Connection": "keep-alive"
    }

    payload = {
        "workflow_id": workflow_id,
        "parameters": {
            "input": content,
            "job_name": job_name,
            "work_time": work_time
        }
    }
    try:
        response = requests.post(
            "https://api.coze.cn/v1/workflow/run",
            headers=headers,
            json=payload,
        )
        # 自动兼容gzip/明文
        try:
            buf = io.BytesIO(response.content)
            with gzip.GzipFile(fileobj=buf) as f:
                raw_text = f.read().decode("utf-8")
        except (OSError, gzip.BadGzipFile):
            raw_text = response.text

        if not raw_text.strip():
            return "简历分析：接口返回空白"
        res_json = json.loads(raw_text)
        data1 = res_json['data']
        if isinstance(data1, str):
            inner_data = json.loads(data1)
        else:
            inner_data = data1
        data2 = inner_data["output"]
        print(data2)
        return data2
    except Exception as err:
        print("简历分析全局异常：", str(err))
        return f"简历分析请求失败：{str(err)}"


# 岗位搜索工作流（已可用原版）
def search_job_recommendation(
    address, compNature, companyName, eduLevel,
    jobName, salaryCap, salaryFloor, salaryKind, workExperience
):
    person_access_token = "pat_qmViHJyLVbCEKbLJFDwByksk5jOXRugsxaX2v8DJKMlMPnsunBch1ftr3IeLD1rP"
    workflow_id = "7647376284037365802"

    headers = {
        "Authorization": f"Bearer {person_access_token}",
        "Content-Type": "application/json",
        "Connection": "keep-alive"
    }

    payload = {
        "workflow_id": workflow_id,
        "parameters": {
            "address": address,
            "compNature": compNature,
            "companyName": companyName,
            "eduLevel": eduLevel,
            "jobName": jobName,
            "salaryCap": salaryCap,
            "salaryFloor": salaryFloor,
            "salaryKind": salaryKind,
            "workExperience": workExperience
        }
    }
    try:
        response = requests.post(
            "https://api.coze.cn/v1/workflow/run",
            headers=headers,
            json=payload,
        )

        # 内层小try：只处理gzip解压
        try:
            buf = io.BytesIO(response.content)
            with gzip.GzipFile(fileobj=buf) as f:
                raw_text = f.read().decode("utf-8")
        except (OSError, gzip.BadGzipFile):
            raw_text = response.text

        print("解压/原始明文：", raw_text)
        if not raw_text.strip():
            return "接口返回空白"
        res_json = json.loads(raw_text)
        data1 = res_json['data']
        # 兼容data1不是字符串的情况
        if isinstance(data1, str):
            inner_data = json.loads(data1)
        else:
            inner_data = data1
        data2 = inner_data["output"]
        return data2

    # 外层配套except，捕获所有网络、JSON解析、键缺失错误
    except Exception as err:
        print("岗位搜索全局异常：", str(err))
        return f"岗位搜索请求失败：{str(err)}"


# AI面试工作流（同时返回 output、output1）
def search_interview(content, job_name, work_time):
    person_access_token = "pat_qmViHJyLVbCEKbLJFDwByksk5jOXRugsxaX2v8DJKMlMPnsunBch1ftr3IeLD1rP"
    workflow_id = "7647337489149575183"
    headers = {
        "Authorization": f"Bearer {person_access_token}",
        "Content-Type": "application/json",
        "Connection": "keep-alive"
    }

    payload = {
        "workflow_id": workflow_id,
        "parameters": {
            "input": content,
            "job_name": job_name,
            "work_time": work_time
        }
    }
    try:
        response = requests.post(
            "https://api.coze.cn/v1/workflow/run",
            headers=headers,
            json=payload,
        )
        # 自动兼容gzip/明文
        try:
            buf = io.BytesIO(response.content)
            with gzip.GzipFile(fileobj=buf) as f:
                raw_text = f.read().decode("utf-8")
        except (OSError, gzip.BadGzipFile):
            raw_text = response.text

        if not raw_text.strip():
            return {"output": "", "output1": "AI面试：接口返回空白"}
        res_json = json.loads(raw_text)
        data1 = res_json['data']
        if isinstance(data1, str):
            inner_data = json.loads(data1)
        else:
            inner_data = data1
        res_data = {
            "output": inner_data["output"],
            "output1": inner_data["output1"]
        }
        print(res_data)
        return res_data
    except Exception as err:
        print("AI面试全局异常：", str(err))
        return {"output": "", "output1": f"AI面试请求失败：{str(err)}"}


# 纯面试追问工作流（提交答案调用）
def search_interview_answer(content, job_name, work_time):
    person_access_token = "pat_qmViHJyLVbCEKbLJFDwByksk5jOXRugsxaX2v8DJKMlMPnsunBch1ftr3IeLD1rP"
    workflow_id = "7651541221206163508"
    headers = {
        "Authorization": f"Bearer {person_access_token}",
        "Content-Type": "application/json",
        "Connection": "keep-alive"
    }
    payload = {
        "workflow_id": workflow_id,
        "parameters": {
            "input": content,
            "job_name": job_name,
            "work_time": work_time
        }
    }
    try:
        response = requests.post(
            "https://api.coze.cn/v1/workflow/run",
            headers=headers,
            json=payload,
        )
        # 自动兼容gzip/明文
        try:
            buf = io.BytesIO(response.content)
            with gzip.GzipFile(fileobj=buf) as f:
                raw_text = f.read().decode("utf-8")
        except (OSError, gzip.BadGzipFile):
            raw_text = response.text

        if not raw_text.strip():
            return {"output": "", "output1": "面试回答：接口返回空白"}
        res_json = json.loads(raw_text)
        data1 = res_json['data']
        if isinstance(data1, str):
            inner_data = json.loads(data1)
        else:
            inner_data = data1
        return {
            "output": "",
            "output1": inner_data["output1"]
        }
    except Exception as err:
        print("面试回答全局异常：", str(err))
        return {"output": "", "output1": f"AI面试回答请求失败：{str(err)}"}

# 求职指导专用工作流
def search_guide(content, job_name, work_time):
    token = "pat_qmViHJyLVbCEKbLJFDwByksk5jOXRugsxaX2v8DJKMlMPnsunBch1ftr3IeLD1rP"
    workflow_id = "7651553869118324736"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "Connection": "keep-alive"
    }
    payload = {
        "workflow_id": workflow_id,
        "parameters": {
            "input": content,
            "job_name": job_name,
            "work_time": work_time
        }
    }
    try:
        resp = requests.post(
            "https://api.coze.cn/v1/workflow/run",
            headers=headers,
            json=payload,
        )
        # 自动兼容gzip/明文
        try:
            buf = io.BytesIO(resp.content)
            with gzip.GzipFile(fileobj=buf) as f:
                raw_text = f.read().decode("utf-8")
        except (OSError, gzip.BadGzipFile):
            raw_text = resp.text

        if not raw_text.strip():
            return {"output": "", "output1": "求职指导：接口返回空白"}
        res_json = json.loads(raw_text)
        data1 = res_json["data"]
        if isinstance(data1, str):
            run_data = json.loads(data1)
        else:
            run_data = data1
        return {
            "output": "",
            "output1": run_data["output1"]
        }
    except Exception as err:
        print("求职指导全局异常：", str(err))
        return {"output": "", "output1": f"求职指导生成失败：{str(err)}"}

if __name__ == '__main__':
    search_job("熟练 Java 后端开发，有项目实战经验，擅长协作与问题优化。","程序员","5")