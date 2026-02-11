#!/usr/bin/env python3
"""
AI Collaboration Framework Builder Script

This script automates the creation of a production-grade AI multi-agent
collaboration framework with all optimizations included.
"""

import os
import json
from pathlib import Path
from datetime import datetime


def create_framework_structure(base_path: str, project_name: str) -> dict:
    """Create the complete framework directory structure."""
    
    base = Path(base_path) / project_name
    
    directories = {
        'src': base / 'src',
        'docs': base / 'docs',
        'examples': base / 'examples',
        'tests': base / 'tests',
    }
    
    for dir_path in directories.values():
        dir_path.mkdir(parents=True, exist_ok=True)
    
    return {
        'base': str(base),
        'directories': {k: str(v) for k, v in directories.items()},
        'created_at': datetime.now().isoformat()
    }


def create_init_file(src_path: str) -> None:
    """Create __init__.py file."""
    init_file = Path(src_path) / '__init__.py'
    init_file.write_text('''"""
AI Collaboration Framework

A production-grade framework for multi-agent AI collaboration with:
- Shared context system
- QA validation
- Architecture decision records
- Knowledge base management
- Feedback loops
- Adaptive workflows
"""

__version__ = "1.0.0"
__author__ = "AI Collaboration Framework Team"

from .ai_collaboration_framework import (
    SharedContext,
    QAValidator,
    ArchitectureDecisionRecordSystem,
    DesignPatternLibrary,
    RequirementTemplateLibrary,
    ProjectHistory,
    FeedbackLoop,
    AdaptiveWorkflow,
)

__all__ = [
    "SharedContext",
    "QAValidator",
    "ArchitectureDecisionRecordSystem",
    "DesignPatternLibrary",
    "RequirementTemplateLibrary",
    "ProjectHistory",
    "FeedbackLoop",
    "AdaptiveWorkflow",
]
''')


def create_gitignore(base_path: str) -> None:
    """Create .gitignore file."""
    gitignore = Path(base_path) / '.gitignore'
    gitignore.write_text('''# Byte-compiled / optimized / DLL files
__pycache__/
*.py[cod]
*$py.class

# Distribution / packaging
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Unit test / coverage reports
htmlcov/
.tox/
.nox/
.coverage
.coverage.*
.cache
nosetests.xml
coverage.xml
*.cover
.hypothesis/
.pytest_cache/

# Environments
.env
.venv
env/
venv/
ENV/
env.bak/
venv.bak/

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db
''')


def create_requirements_txt(base_path: str) -> None:
    """Create requirements.txt file."""
    req_file = Path(base_path) / 'requirements.txt'
    req_file.write_text('''crewai>=0.1.0
langchain>=0.1.0
langchain-openai>=0.0.1
python-dotenv>=1.0.0
pydantic>=2.0.0
pytest>=7.0.0
pytest-cov>=4.0.0
''')


def create_setup_py(base_path: str, project_name: str) -> None:
    """Create setup.py file."""
    setup_file = Path(base_path) / 'setup.py'
    setup_file.write_text(f'''from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="{project_name}",
    version="1.0.0",
    author="AI Collaboration Framework Team",
    author_email="team@example.com",
    description="A production-grade AI multi-agent collaboration framework",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/{project_name}",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=[
        "crewai>=0.1.0",
        "langchain>=0.1.0",
        "langchain-openai>=0.0.1",
        "python-dotenv>=1.0.0",
        "pydantic>=2.0.0",
    ],
)
''')


def create_license(base_path: str) -> None:
    """Create MIT LICENSE file."""
    license_file = Path(base_path) / 'LICENSE'
    license_file.write_text('''MIT License

Copyright (c) 2026 AI Collaboration Framework Team

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
''')


def main():
    """Main function to build the framework."""
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python build_framework.py <base_path> [project_name]")
        print("Example: python build_framework.py /home/ubuntu my-framework")
        sys.exit(1)
    
    base_path = sys.argv[1]
    project_name = sys.argv[2] if len(sys.argv) > 2 else "ai-collaboration-framework"
    
    print(f"🚀 Building AI Collaboration Framework: {project_name}")
    print(f"   Location: {base_path}")
    
    # Create structure
    structure = create_framework_structure(base_path, project_name)
    print(f"✅ Created directory structure")
    
    # Create files
    project_path = Path(structure['base'])
    create_init_file(str(structure['directories']['src']))
    create_gitignore(str(project_path))
    create_requirements_txt(str(project_path))
    create_setup_py(str(project_path), project_name)
    create_license(str(project_path))
    
    print(f"✅ Created configuration files")
    print(f"\n📦 Framework structure created successfully!")
    print(f"   Base path: {structure['base']}")
    print(f"   Next steps:")
    print(f"   1. Copy framework files to src/")
    print(f"   2. Create documentation in docs/")
    print(f"   3. Add examples to examples/")
    print(f"   4. Run: cd {structure['base']} && git init")


if __name__ == "__main__":
    main()
