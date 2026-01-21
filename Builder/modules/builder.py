import subprocess


def find_msbuild():
    vswhere = r"C:\Program Files (x86)\Microsoft Visual Studio\Installer\vswhere.exe"
    result = subprocess.run(
        [
            vswhere,
            "-latest",
            "-products",
            "*",
            "-requires",
            "Microsoft.Component.MSBuild",
            "-find",
            "MSBuild\\**\\Bin\\MSBuild.exe",
        ],
        capture_output=True,
        text=True,
    )

    path = result.stdout.strip()
    if not path:
        raise FileNotFoundError("MSBuild.exe not found via vswhere.")
    return path


def build_project(sln_path):
    msbuild_path = find_msbuild()
    subprocess.run(
        [msbuild_path, sln_path, "/p:Configuration=Release", "/p:Platform=x64"],
        check=True,
    )
