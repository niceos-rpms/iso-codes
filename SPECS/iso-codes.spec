Name:           iso-codes
Version:        4.20.1
Release:        1%{?dist}
Summary:        A set of ISO standard codes for use in software
Summary(ru):    Набор стандартизированных кодов ISO для использования в программном обеспечении
License:        LGPL-2.1-or-later
URL:            https://salsa.debian.org/iso-codes-team/iso-codes
Source0:        https://salsa.debian.org/iso-codes-team/%{name}/-/archive/v%{version}/%{name}-v%{version}.tar.gz
BuildArch:      noarch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gettext
BuildRequires:  make
BuildRequires:  python3

%description
iso-codes provides ISO standards data for use in software. It includes common lists
and identifiers for languages, countries, currencies, scripts, and other standards.
These codes help ensure interoperability and consistent representation of data
across applications.

%description -l ru
iso-codes — набор стандартных кодов ISO для использования в программных проектах.
Включает коды для языков, стран, валют, письменностей и других стандартов. Эти коды
используются для унификации данных и обеспечения совместимости между приложениями.

%package devel
Summary:        Development files for iso-codes
Summary(ru):    Файлы разработки для iso-codes
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-devel
This subpackage contains pkg-config metadata for iso-codes.

%description -l ru -n %{name}-devel
Подпакет содержит метаданные pkg-config для iso-codes.

%prep
%autosetup -n %{name}-v%{version}

# RU: Символ '&' не обрабатывается с помощью xmllint; заменяем его на "and".
# EN: The '&' character is not handled by xmllint; replace it with "and".
sed -i 's/ & / and /g' data/iso_3166-2.json

%build
%meson
%meson_build


%install
%meson_install


%find_lang %{name} --all-name

%files -f %{name}.lang
%doc CHANGELOG.md README.md
%dir %{_datadir}/iso-codes
%dir %{_datadir}/xml/iso-codes
%{_datadir}/iso-codes
%{_datadir}/xml/iso-codes/*.xml

%files devel
%{_datadir}/pkgconfig/iso-codes.pc

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 4.20.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
