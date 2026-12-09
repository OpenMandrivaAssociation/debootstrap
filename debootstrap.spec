%define debug_package %{nil}

Summary:	Bootstrap a basic Debian system
Name:		debootstrap
Version:	1.0.145
Release:	1
# https://snapshot.debian.org/file/2333c224db4fd14bc12e141e90be4ffe4b7ebab3
Source0:	debootstrap_%{version}.tar.gz
Source1:	ubuntu-archive-keyring.gpg
License:	MIT
Group:		System/Configuration/Packaging
URL:		https://packages.debian.org/unstable/admin/debootstrap
BuildArch:	noarch
BuildRequires:	make

%description
debootstrap creates a Debian base system from scratch, without requiring
dpkg or apt to already be installed. It downloads .deb files from a mirror
and unpacks them into a directory which can then be chrooted into.

%prep
%setup -qn %{name}
perl -pi -e 's,qw\(/usr/lib /lib\),qw\(%{_libdir} /%{_lib}\),' functions

%build
%make

%install
%makeinstall_std
# Upstream makefile hardcodes /usr/sbin. The sbindir macro is /usr/bin.
if [ "%{_sbindir}" != "/usr/sbin" ]; then
	install -D -m 755 %{buildroot}/usr/sbin/%{name} %{buildroot}%{_sbindir}/%{name}
	rm -f %{buildroot}/usr/sbin/%{name}
	rmdir %{buildroot}/usr/sbin || :
fi
install -D -m 644 %{name}.8 %{buildroot}%{_mandir}/man8/%{name}.8
mkdir -p %{buildroot}%{_datadir}/keyrings
install -m 644 %{SOURCE1} %{buildroot}%{_datadir}/keyrings/

%files
%doc TODO README
%{_sbindir}/%{name}
%{_datadir}/%{name}
%{_datadir}/keyrings/ubuntu-archive-keyring.gpg
%{_mandir}/man8/%{name}.8*
