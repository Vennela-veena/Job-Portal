jobs = []
applications = {}
while True:
    print("\n=== Job Portal Menu ===")
    print("1. Post Job")
    print("2. View Jobs")
    print("3. Apply for Job")
    print("4. View Applicants")
    print("5. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        job_id = len(jobs) + 1
        title = input("Enter Job Title: ")
        company = input("Enter Company Name: ")
        salary = int(input("Enter Salary: "))
        jobs.append({"id": job_id, "title": title, "company": company, "salary": salary})
        applications[job_id] = []
        print("✅ Job posted successfully!")
    elif choice == "2":
        if not jobs:
            print("⚠️ No jobs available.")
        else:
            for job in jobs:
                print(f"ID:{job['id']} | {job['title']} at {job['company']} | Salary: {job['salary']}")
    elif choice == "3":
        if not jobs:
            print("⚠️ No jobs to apply.")
        else:
            job_id = int(input("Enter Job ID: "))
            if job_id in applications:
                name = input("Enter Your Name: ")
                score = int(input("Enter Your Score: "))
                applications[job_id].append({"name": name, "score": score})
                print("✅ Application submitted!")
            else:
                print("⚠️ Invalid Job ID.")
    elif choice == "4":
        job_id = int(input("Enter Job ID: "))
        if job_id in applications and applications[job_id]:
            print(f"--- Applicants for Job {job_id} ---")
            for app in sorted(applications[job_id], key=lambda x: x["score"], reverse=True):
                print(f"{app['name']} | Score: {app['score']}")
        else:
            print("⚠️ No applicants yet.")
    elif choice == "5":
        print("👋 Exiting Job Portal. Goodbye!")
        break
    else:
        print("⚠️ Invalid choice. Try again.")