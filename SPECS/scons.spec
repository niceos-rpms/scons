Name:           scons
Version:        4.9.1
Release:        1%{?dist}
Summary:        SCons software construction tool
Summary(ru):    Система сборки SCons

License:        MIT
URL:            https://sourceforge.net/projects/scons
Source0:        https://downloads.sourceforge.net/scons/SCons-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-setuptools
BuildRequires:  python3-xml

Requires:       python3
Requires:       python3-xml

%description
SCons is a software construction tool written in Python. It automates building
and managing projects, supports parallel builds, automatic dependency tracking,
and an extensible architecture.

%description -l ru
SCons — система сборки программного обеспечения на Python. Она автоматизирует
сборку и управление проектами, поддерживает параллельную сборку, автоматическое
определение зависимостей и расширяемую архитектуру.

%prep
%autosetup -n scons-%{version}

%build
python3 -m pip wheel -w dist --no-build-isolation --no-deps --no-cache-dir .

%install
python3 -m pip install --ignore-installed --no-deps --root=%{buildroot} \
    --no-index --no-user --find-links=dist SCons

mkdir -p %{buildroot}%{_mandir}/man1
install -m 0644 *.1 %{buildroot}%{_mandir}/man1/

%{_fixperms} %{buildroot}/*

%files
%{python3_sitelib}/
%{_bindir}/scons*
%{_mandir}/man1/*

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 4.9.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
