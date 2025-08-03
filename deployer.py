import os
import shutil
import subprocess

def deploy_with_terraform(code_path):
    terraform_dir = os.path.abspath("terraform")
    code_path = code_path.replace("\\", "/")

     #  Copy "start_flask.sh" to "terraform/scripts/"
    start_script_src = os.path.join(code_path, "scripts", "start_flask.sh")
    start_script_dst = os.path.join(terraform_dir, "scripts", "start_flask.sh")
    os.makedirs(os.path.dirname(start_script_dst), exist_ok=True)

    if os.path.exists(start_script_src):
        shutil.copy(start_script_src, start_script_dst)
    else:
        # use default start_flask.sh
        fallback_script = os.path.abspath("default_files/start_flask.sh")
        if not os.path.exists(fallback_script):
            return {"error": "Neither project nor default start_flask.sh found"}
        shutil.copy(fallback_script, start_script_dst)
    
    # Write the project directory path into the variable file
    tfvars_path = os.path.join(terraform_dir, "terraform.tfvars")
    with open(tfvars_path, "w") as f:
        f.write(f'app_dir = "{code_path}"\n')

    # Initialize Terraform
    init_result = subprocess.run(["terraform", "init"], cwd=terraform_dir)
    if init_result.returncode != 0:
        return {"error": "Terraform init failed"}

    # Apply Terraform configuration
    apply_result = subprocess.run(
        ["terraform", "apply", "-auto-approve", "-var-file=public_ip.auto.tfvars"],
        cwd=terraform_dir
    )
    if apply_result.returncode != 0:
        return {"error": "Terraform apply failed"}

    # Obtain the output of public_ip
    output_result = subprocess.run(
        ["terraform", "output", "-raw", "public_ip"],
        cwd=terraform_dir,
        capture_output=True,
        text=True
    )

    if output_result.returncode != 0:
        return {"error": "Failed to get public IP"}

    public_ip = output_result.stdout.strip()

    # Write public IP into env file for use in start_flask.sh via Terraform template
    ip_env_path = os.path.join(terraform_dir, "public_ip.auto.tfvars")
    with open(ip_env_path, "w") as f:
        f.write(f'public_ip = "{public_ip}"\n')
    print(f"[INFO] Wrote public_ip.auto.tfvars at {ip_env_path}")

    return {"public_ip": public_ip}
