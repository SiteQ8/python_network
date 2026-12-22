<!-- logo -->
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="about/logo-dark.svg">
    <img src="about/logo.svg" height="84" alt="Python Network">
  </picture>
</p>
<!-- /logo -->

# Python Network

Two small Python scripts for lessons on networks. One sets up a router over Telnet, the other looks for the names under a domain.

They are for learning, and for networks and domains you own or have written permission to test. Testing a system without permission is a crime in Kuwait and across the Gulf, whatever the intention.

## The scripts

| Script | What it does | How it is run |
|---|---|---|
| [Telnet](Telnet) | Signs in to one Cisco router over Telnet, gives it two loopback addresses, puts its interfaces in OSPF area 0, and prints the session | `python2 Telnet` |
| [subdomains](subdomains) | Takes names from a list, asks for `http://name.domain` with each one, and prints those that answer | `python3 subdomains example.com` |

## Before you run them

- `Telnet` is written for Python 2 and does not start on Python 3. The address of the router, `192.168.122.71`, and its enable password, `cisco`, are written in the script, so change them to those of your lab.
- Telnet sends the password across the network unencrypted. Keep it to a lab, and use SSH on real equipment.
- `subdomains` needs the `requests` package, and a list that is not in this repository: a file named `subdomain.txt` in the folder you run it from, with one name on each line.
- `subdomains` sets no time limit, so a host that accepts the connection and never answers holds it up.

<!-- about -->
## The author and the book

<a href="https://cyberingulf.3li.info/"><img src="about/books-en.webp" width="360" align="right" alt="The two books standing side by side, the English textbook in front and the Arabic reference behind it"></a>

Python Network is by [Ali AlEnezi](https://3li.info), a senior security architect in Kuwait who leads security architecture at one of the largest financial institutions in the country and chairs cybersecurity risk committees in the financial sector in Kuwait and the Arabian Gulf.

Its information is used to update his textbook, [Cybersecurity in the Gulf](https://cyberingulf.3li.info/). When the router example is written again over SSH, the chapter on networks shows the two side by side, so the reader can see the difference in the traffic. It adds:

- A router set up over Telnet, where a student sees why SSH took its place: the password crosses the network unencrypted (chapter 8, Network and Cloud Security, Residency and Sovereignty)
- A simple way for a defender to see which names of a domain answer from the internet, by trying a list (chapter 8, Network and Cloud Security, Residency and Sovereignty)

<br clear="both">

<div dir="rtl">

## عن الأداة والكتاب

<a href="https://gulfcyber.3li.info/"><img src="about/books-ar.webp" width="360" align="left" alt="الكتابان واقفان جنبا إلى جنب، المرجع العربي في الأمام والكتاب الإنجليزي خلفه"></a>

&rlm;Python Network مجموعة صغيرة بلغة بايثون لدروس الشبكات، فيها برنامج يضبط موجها باتصال Telnet، وآخر يبحث عن الأسماء الفرعية لنطاق.

أعدها [علي العنزي](https://3li.info)، وهو مهندس وقيادي في أمن المعلومات يقود هندسة الأمن في إحدى كبرى المؤسسات المالية في الكويت، ويرأس لجانا لمخاطر الأمن السيبراني في القطاع المالي في الكويت والخليج العربي.

تستخدم معلومات الأداة في تحديث كتابه [«المرجع الخليجي الشامل في الأمن السيبراني»](https://gulfcyber.3li.info/).

حين يكتب مثال الموجه من جديد باستخدام SSH يعرض فصل الشبكات المثالين معا، ليرى القارئ الفرق بينهما في حركة الشبكة.

- طريقة بسيطة يعرف بها المدافع ما يظهر من نطاقه على الإنترنت، وهي تجربة قائمة من الأسماء عليه (الفصل 2، التهديدات والمهاجمون)
- مثال على ضبط موجه باتصال Telnet، يرى فيه الطالب لماذا حل SSH محله، لأن كلمة المرور تمر في الشبكة دون تشفير (الفصل 7، أمن الشبكات)

<br clear="both">

</div>
<!-- /about -->

## License

MIT, see [LICENSE](LICENSE).
