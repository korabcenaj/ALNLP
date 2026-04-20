from label_studio_sdk import Client
import os

def upload_to_label_studio(api_url, api_key, project_id, data_file):
    ls = Client(api_url, api_key)
    project = ls.get_project(project_id)
    with open(data_file, 'r', encoding='utf-8') as f:
        tasks = [{"data": {"text": line.strip()}} for line in f if line.strip()]
    project.import_tasks(tasks)
    print(f"Uploaded {len(tasks)} tasks to Label Studio project {project_id}")

def main():
    api_url = os.environ.get('LABEL_STUDIO_URL', 'http://localhost:8080')
    api_key = os.environ.get('LABEL_STUDIO_API_KEY', 'changeme')
    project_id = int(os.environ.get('LABEL_STUDIO_PROJECT_ID', '1'))
    data_file = '../data/albanian_corpus_dedup.txt'
    upload_to_label_studio(api_url, api_key, project_id, data_file)

if __name__ == '__main__':
    main()
