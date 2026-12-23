# <img src="about/mark.svg" width="36" height="36" alt="" align="center"> Python Network

<!-- film -->
![Ten seconds of Python Network: the script asks for a name and two passwords and shows neither password, and in the same session both pass over the network as plain text](about/flow.gif)

Two scripts for networking lessons. The first shows a password crossing the network in the clear.

**[How it works](https://github.3li.info/python_network/)** | [بالعربية](#بالعربية)
<!-- /film -->

One sets up a router over Telnet, the other looks for the names under a domain.

They are for learning, and for networks and domains you own or have written permission to test. Testing a system without permission is a crime in Kuwait and across the Gulf, whatever the intention.

## The scripts

| Script | What it does | How it is run |
|---|---|---|
| [Telnet](Telnet) | Signs in to one Cisco router over Telnet, gives it two loopback addresses, puts its interfaces in OSPF area 0, and prints the session | `python3 Telnet 192.168.122.71` |
| [subdomains](subdomains) | Takes names from a list, asks for `http://name.domain` with each one, and prints those that answer | `python3 subdomains example.com` |

## Before you run them

- Prefer SSH. Telnet sends the password and every command across the network unencrypted, so keep the first script to a closed lab.
- `Telnet` needs Python 3 and nothing else. It asks for your user name, your password and the enable password, and keeps none of them. A virtual lab often gives each router a port of its own, and the port goes after the address: `python3 Telnet 127.0.0.1 5000`.
- In your own lab, Wireshark or tcpdump show you what the second window of the film shows: the name and both passwords as they cross the network. The listener in the film is a few lines of my own and is not in this repository.
- `subdomains` needs the `requests` package, and a list that is not in this repository: a file named `subdomain.txt` in the folder you run it from, with one name on each line.
- `subdomains` waits five seconds for each name, and passes over one that has not answered by then.
- `python3 tests/test_scripts.py` tries both scripts without a network.

<!-- about -->
## In my textbook

<a href="https://cyberingulf.3li.info/"><img src="about/books-en.webp" width="280" align="right" alt="The two books standing side by side, the English textbook in front and the Arabic reference behind it"></a>

Chapter 8 of my textbook, [Cybersecurity in the Gulf](https://cyberingulf.3li.info/), uses the first script to show why SSH took the place of Telnet, and the second to find out which names of a domain answer from the internet.

Python Network is the work of [Ali AlEnezi](https://3li.info), a senior security architect in Kuwait. [My other tools](https://github.3li.info/)

<br clear="both">

<div dir="rtl">

## بالعربية

<!-- film-ar -->
برنامجان صغيران لدروس الشبكات، يريك أولهما كلمة المرور وهي تمر في الشبكة مقروءة.

**[شرحها](https://github.3li.info/python_network/ar/)**
<!-- /film-ar -->

<a href="https://gulfcyber.3li.info/"><img src="about/books-ar.webp" width="280" align="left" alt="الكتابان واقفان جنبا إلى جنب، المرجع العربي في الأمام والكتاب الإنجليزي خلفه"></a>

يعرض الفصل السابع من كتابي [«المرجع الخليجي الشامل في الأمن السيبراني»](https://gulfcyber.3li.info/) البرنامج الأول ليرى الطالب لماذا حل SSH محل Telnet، ويعرض الفصل الثاني البرنامج الآخر ليعرف المدافع ما يرد من أسماء نطاقه على الإنترنت.

&rlm;Python Network من عمل [علي العنزي](https://3li.info)، وهو مهندس وقيادي في أمن المعلومات في الكويت، و[هذه بقية أدواتي](https://github.3li.info/ar/).

<br clear="both">

</div>
<!-- /about -->

## License

MIT, see [LICENSE](LICENSE).
