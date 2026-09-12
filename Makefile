prefix = /usr/local
datarootdir = $(prefix)/share

all: install installservice

install:
	python3 -m compileall -q server
	mkdir -p $(DESTDIR)$(datarootdir)/sr2-redwango/
	cp -r server/* $(DESTDIR)$(datarootdir)/sr2-redwango/

installservice:
	install -m 644 systemd/sr2-redwango.service /usr/lib/systemd/system/
	systemctl enable sr2-redwango.service
	systemctl daemon-reload
	systemctl restart sr2-redwango.service
