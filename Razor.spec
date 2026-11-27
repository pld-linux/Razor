#
# Conditional build:
%bcond_without	tests		# don't perform "make test"
#
Summary:	Collection of files for checking, reporting, and revoking spam
Summary(pl.UTF-8):	Zbiór plików do sprawdzania, raportowania i odrzucania spamu
Name:		Razor
Version:	2.88
Release:	1
License:	Artistic
Group:		Applications/Mail
Source0:	https://cpan.metacpan.org/authors/id/T/TO/TODDR/Razor2-Client-Agent-%{version}.tar.gz
# Source0-md5:	0f53453876df70e157ebcff0594c00ec
URL:		https://github.com/cpan-authors/Razor2-Client-Agent
BuildRequires:	perl-Time-HiRes
BuildRequires:	perl-URI
BuildRequires:	perl-devel >= 1:5.8.0
BuildRequires:	rpm-perlprov >= 4.1-13
Requires:	perl-Razor = %{version}-%{release}
Obsoletes:	perl-Vipuls-Razor-V1
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Vipul's Razor is a distributed, collaborative, spam detection,
reporting, and filtering network. The primary focus of the system is
to identify and remove all email spam from the internet.

%description -l pl.UTF-8
Vipul's Razor jest dystrybuowalną, tworzoną dzięki współpracy siecią,
służącą do wykrywania spamu, raportowania i filtrowania. Podstawowym
zadaniem systemu jest identyfikacja spamu z poczty internetowej.

%package -n perl-Razor
Summary:	Perl modules for Razor
Summary(pl.UTF-8):	Moduły Perla dla Razora
Group:		Development/Languages/Perl

%description -n perl-Razor
Perl modules for Razor, class Razor2::.

%description -n perl-Razor -l pl.UTF-8
Moduły Perla dla Razora, klasa Razor2::.

%prep
%setup -q -n Razor2-Client-Agent-%{version}

%build
%{__perl} Makefile.PL \
	INSTALLDIRS=vendor
%{__make} -j1 \
	OPTIMIZE="%{rpmcflags}"

%{?with_tests:%{__make} test}

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{_sysconfdir}/razor

%{__make} pure_install \
	DESTDIR=$RPM_BUILD_ROOT

rm -f $RPM_BUILD_ROOT%{perl_vendorarch}/auto/Razor2/Preproc/deHTMLxs/.packlist

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc Changes BUGS README.md INSTALL CREDITS FAQ SERVICE_POLICY
%attr(755,root,root) %{_bindir}/*
%{_mandir}/man1/*
%{_mandir}/man5/*

%files -n perl-Razor
%defattr(644,root,root,755)
%dir %{_sysconfdir}/razor
%{perl_vendorarch}/Razor2
%dir %{perl_vendorarch}/auto/Razor2
%dir %{perl_vendorarch}/auto/Razor2/Preproc
%dir %{perl_vendorarch}/auto/Razor2/Preproc/deHTMLxs
%{perl_vendorarch}/auto/Razor2/Preproc/deHTMLxs/deHTMLxs.so
%{_mandir}/man3/*
