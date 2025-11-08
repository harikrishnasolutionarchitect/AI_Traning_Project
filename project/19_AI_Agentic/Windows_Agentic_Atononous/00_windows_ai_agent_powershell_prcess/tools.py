import subprocess
import streamlit as st
#from crewai_tools.tool import BaseTool

#from crewai_tools.base import BaseTool
from crewai_tools import SerperDevTool
#class WindowsTool(BaseTool):
class WindowsTool(SerperDevTool):
    name: str = "Windows Command Tool"
    description: str = "Runs PowerShell commands on the Windows system."

    def _run(self, command: str) -> str:
        """Execute a PowerShell command and return the output."""
        try:
            # Use subprocess to run PowerShell with the provided command
            result = subprocess.run(
                ['powershell', '-Command', command],
                capture_output=True,
                text=True,
                check=True
            )
            return f"Command executed successfully. Output:\n{result.stdout}"
        except subprocess.CalledProcessError as e:
            return f"Error executing command: {e.stderr}"

#class SoftwareInstaller(BaseTool):
class SoftwareInstaller(SerperDevTool):
    name: str = "Software Installer"
    description: str = "Installs software packages on the Windows system using winget."

    def _run(self, software_name: str) -> str:
        """Installs software using the winget package manager."""
        try:
            result = subprocess.run(
                ['winget', 'install', '--id', software_name, '--silent'],
                capture_output=True,
                text=True,
                check=True
            )
            if "Successfully installed" in result.stdout:
                return f"Successfully installed {software_name}."
            return f"Attempted to install {software_name}. Output:\n{result.stdout}"
        except subprocess.CalledProcessError as e:
            return f"Error installing software: {e.stderr}"

# Create instances of the tools
windows_command_tool = WindowsTool()
software_installer_tool = SoftwareInstaller()
