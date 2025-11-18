Name:		python-pydantic_settings
Version:	2.12.0
Release:	1
Source0:	https://files.pythonhosted.org/packages/source/p/pydantic_settings/pydantic_settings-%{version}.tar.gz
Summary:	Settings management using Pydantic
URL:		https://pypi.org/project/pydantic_settings/
License:	None
Group:		Development/Python
BuildRequires:	python
BuildSystem:	python
BuildArch:	noarch

%description
Settings management using Pydantic

%files
%{py_sitedir}/pydantic_settings
%{py_sitedir}/pydantic_settings-*.*-info
