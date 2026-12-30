# Projects

Small security tools in Python, plus charts from my university coursework.

## Security tools

Python 3.11+, no packages to install. Run each one from its own folder.

### [SSH Log Analyzer](ssh-log-analyzer)

Finds IPs that are brute-forcing SSH logins, and shows if one of them got in.

```
$ python analyzer.py sample.log
203.0.113.7: 8 failed logins in 10 min
198.51.100.23: 6 failed logins in 10 min
  then logged in as sara
```

Slow attacks, or attacks spread over many IPs, are not detected.

### [Cisco Config Auditor](cisco-config-auditor)

Checks a saved `show running-config` for weak settings such as Telnet, default SNMP communities and plain text passwords.

```
$ python auditor.py weak.txt
```

It covers common mistakes, not a full benchmark.

### [File Integrity Monitor](file-integrity-monitor)

Saves SHA-256 hashes of a folder and reports files that were added, deleted or modified.

```
$ python monitor.py save my_folder
$ python monitor.py check my_folder
```

Run the tests in any of these folders with `python -m unittest`.

## Coursework charts

Built with HTML, JavaScript and Plotly. Open them in a browser.

- [Poland 2023 election results](dashboard-bar-and-pie.html)
- [Population of the Nordic countries](pie-chart-scandinavia.html)
- [Wine production](wine-production-bar-chart.html)
- [Linear function](linear-function-graph.html)
