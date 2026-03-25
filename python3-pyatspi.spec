%define		module	pyatspi
Summary:	AT-SPI Python 3 bindings
Summary(pl.UTF-8):	Wiązania AT-SPI dla Pythona 3
Name:		python3-%{module}
Version:	2.58.2
Release:	1
License:	LGPL v2
Group:		Development/Languages/Python
Source0:	https://download.gnome.org/sources/pyatspi/2.58/%{module}-%{version}.tar.xz
# Source0-md5:	f7e9e8434159258031661ef9b86cc081
URL:		https://wiki.linuxfoundation.org/accessibility/d-bus
BuildRequires:	meson >= 0.46.0
BuildRequires:	ninja >= 1.5
BuildRequires:	pkgconfig
BuildRequires:	python-pygobject3-common-devel >= 3.0.0
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 2.042
BuildRequires:	tar >= 1:1.22
BuildRequires:	xz
BuildRequires:	python3-devel >= 1:3.2
%if %{with tests}
BuildRequires:	at-spi2-core-devel >= 2.46.0
BuildRequires:	dbus-devel >= 1.0
BuildRequires:	glib2-devel >= 1:1.36.0
BuildRequires:	libxml2-devel >= 2.0
%endif
Requires:	at-spi2-core >= 2.46.0
Requires:	dbus-libs >= 1.0
Requires:	glib2 >= 1:1.36.0
Requires:	gobject-introspection
# gi.overrides.Atspi
Requires:	python3-atspi >= 2.58
Requires:	python3-modules >= 1:3.2
Requires:	python3-pygobject3 >= 3.0.0
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
This package provides AT-SPI Python 3 bindings.

%description -l pl.UTF-8
Ten pakiet dostarcza wiązania AT-SPI dla Pythona 3.

%prep
%setup -q -n %{module}-%{version}

%build
%meson

%meson_build

%install
rm -rf $RPM_BUILD_ROOT

%meson_install

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc AUTHORS NEWS README.md
%{py3_sitescriptdir}/pyatspi
