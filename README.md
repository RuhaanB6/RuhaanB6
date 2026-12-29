<div align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/still.svg">
    <img width="100%" src="assets/wave.svg" alt="Ruhaan Bhargav | Software Engineering · Machine Intelligence · Security · Mathematics">
  </picture>
  <br>
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/intro-still.svg">
    <img src="assets/intro.svg" alt="building software across the stack">
  </picture>
  <br>
  <img src="assets/purdue.svg" alt="Purdue University · Computer Science &amp; Mathematics · Class of 2028">
</div>

<p align="center">Open to <strong>Summer 2027</strong> internships, co-ops and undergraduate research opportunities.</p>

<p align="center">
  <a href="https://ruhaan.dev/">Portfolio</a> ·
  <a href="https://www.linkedin.com/in/ruhaan-bhargav/">LinkedIn</a> ·
  <a href="https://github.com/RuhaanB6">GitHub</a> ·
  <a href="mailto:ruhaan.bhargav@outlook.com">Email</a>
</p>

## Featured projects

<table>
<tr>
<td width="49%" valign="top">
<strong><a href="https://github.com/RuhaanB6/envoi">Envoi</a></strong>
<br>A pen-pal app with timed delivery. I wanted to make digital communication feel like it has weight, and also learn databases and security. So my <a href="https://github.com/RuhaanB6/envoi/blob/master/backend/app/queries.py">queries</a> were written in raw SQL to understand them completely, and all authentication done from scratch
<br><em>React, TypeScript, FastAPI</em>
</td>
<td width="49%" valign="top">
<strong><a href="https://github.com/RuhaanB6/PageReader">PageReader</a></strong>
<br>During my research internship at IIT Jodhpur, I used OpenCV to help blind and low-vision readers frame a page and hear it read aloud.
<br><em>Kotlin, CameraX</em> · <a href="https://github.com/RuhaanB6/pagereader-android">Early scaffold</a>
</td>
</tr>
<tr>
<td width="49%" valign="top">
<strong><a href="https://github.com/RuhaanB6/Quantum-Circuit-Simulator">Quantum Circuit Simulator</a></strong>
<br>I’m designing a C++ simulator that updates pairs of amplitudes in place. I plan to <a href="https://github.com/RuhaanB6/Quantum-Circuit-Simulator/blob/main/tests/plan.md">check a Bell state</a> against Qiskit using Python.
</td>
<td width="49%" valign="top">
<strong><a href="https://github.com/RuhaanB6/azimuth">Azimuth</a></strong>
<br>What could I see tonight? I’m planning a stargazing app that uses a location and date to calculate when to look and in which direction.
</td>
</tr>
</table>

**[Prediction Market Microstructure](https://github.com/TrinidadSeg/Order-Book-Trading)** · BoilerQuant

I collected Bitcoin prediction-market data and [implemented Hawkes models in Python](https://github.com/TrinidadSeg/Order-Book-Trading/blob/main/notebooks/hawkes_process_microstructure.ipynb) to study trade clustering. At the Spring 2026 BoilerQuant symposium, I presented and defended my analysis of 153 trades in 51 minutes on one contract. My impression from that sample was that clustering faded more like a power law than the exponential decay I tested.

**Pacman AI** · Purdue CS 471

In [UC Berkeley’s educational framework](https://ai.berkeley.edu/), I implemented search agents, compared minimax and expectimax, and used probabilistic inference and Q-learning.

## About me

I’m Ruhaan Bhargav, a software developer pursuing a B.S. in Computer Science and a B.S. in Mathematics at Purdue University. I expect to graduate in May 2028. I’m interested in machine intelligence, systems programming and security.

I’ve built full-stack applications with React and FastAPI, worked on accessible reading tools and written embedded Rust for avionics. Lately I’ve been exploring backend architecture and the scientific computing behind quantum simulation. Outside of software, I’m fascinated by theoretical physics and astronomy.

## Technical toolkit

<img src="assets/icons/python.svg" width="18" alt=""> **Languages** · Python, C++, C, Java, TypeScript, JavaScript, Kotlin, Rust, SQL<br>
<img src="assets/icons/rust.svg" width="18" alt=""> **Systems & embedded** · Linux, Embassy, CAN bus<br>
<img src="assets/icons/react.svg" width="18" alt=""> **Frontend** · React, HTML, CSS<br>
<img src="assets/icons/fastapi.svg" width="18" alt=""> **Backend & databases** · FastAPI, PostgreSQL, psycopg, REST APIs<br>
<img src="assets/icons/opencv.svg" width="18" alt=""> **Vision & scientific computing** · OpenCV, PyTorch, NumPy, SciPy, pandas<br>
<img src="assets/icons/docker.svg" width="18" alt=""> **Development & testing** · Git, Docker, JUnit, pytest

## Engineering experience

| Area | What I’ve worked on |
| --- | --- |
| Backend engineering | [Testing overlapping deliveries](https://github.com/RuhaanB6/envoi/blob/master/backend/tests/test_stage3_contract.py#L122), transaction rollbacks and index use in query plans |
| Computer vision | Detecting partially visible pages on Android and reading columns with [DocLayout-YOLO and EasyOCR](https://github.com/RuhaanB6/computer-vision-aid) |
| Mathematical modeling | Fitting a model to event times to estimate how the trade rate changes after a trade |
| Algorithms | Choosing moves against an optimal opponent or one that acts randomly |
| Embedded systems | Reading inertial and pressure sensors and sending rocket telemetry over a CAN bus |
| Teaching | Writing Java labs and automated graders that give students feedback on their code |

## What drives me

I like finding out what happens underneath an abstraction. Take a quantum gate. On paper it might be a two-by-two matrix. For 20 qubits, I have 1,048,576 amplitudes. How do I pair them up to apply that little matrix? The indices in each pair differ in exactly one bit, the one for the target qubit.

That’s part of what I enjoyed about discrete mathematics, real analysis and the design and analysis of algorithms. I like having to explain why a method works before I trust the result.

## Around Purdue

At **BoilerMake**, I’ve helped lead sponsorships and recruit organizers. For **CS Bridge**, I’ve reviewed Java labs and helped hire teaching assistants. I’ve also mentored students in **BYTES**. I’m an incoming **Purdue CS Student Ambassador**, starting in January 2027.

I wrote sensor software for **Purdue Orbital** and studied quantitative finance with **BoilerQuant**.

<details>
<summary>Behind the mathematics of the banner</summary>

A standing wave on a string has points that stay still as the string vibrates. Each mode fits a whole number of half-wavelengths between the fixed ends. I added modes 2, 3 and 5 together.

$$
y(x,t)=\sum_{n\in\{2,3,5\}} A_n\sin\left(\frac{n\pi x}{L}\right)\cos(n\omega t+\phi_n)
$$

Each sine vanishes at both ends. The five traces vary slightly in amplitude and phase. My [Python script](scripts/profile.py) samples one 12-second cycle, fits cubic curves using the slopes at each sample and writes an SVG that interpolates between frames.

[View the still frame](assets/still.svg)

</details>

[ruhaan.dev](https://ruhaan.dev/) · [<img src="assets/icons/linkedin.svg" width="15" alt=""> LinkedIn](https://www.linkedin.com/in/ruhaan-bhargav/) · [<img src="assets/icons/github.svg" width="15" alt=""> GitHub](https://github.com/RuhaanB6) · [<img src="assets/icons/gmail.svg" width="15" alt=""> ruhaanbhargav6@gmail.com](mailto:ruhaanbhargav6@gmail.com)

<!--
Edit availability and Purdue roles directly above. Update LINES, modes or badges
in scripts/profile.py and run python3 scripts/profile.py from the repository root.
Commit the regenerated SVGs with the source. No scheduled jobs or dependencies.
The recolored logos in assets/icons are from https://simpleicons.org/ (CC0,
v16.42.0 except LinkedIn v11.15.0). Trademarks belong to their respective owners.
-->
