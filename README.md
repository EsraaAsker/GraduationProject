# Virtual Chemistry Laboratory

**Graduation project** — Faculty of Engineering, Computer and Systems Engineering Department, Al-Azhar University, 2024/2025

A web platform for running chemistry experiments without a physical lab. A teacher builds an experiment once — its description and objective, the apparatus, the chemicals, the chemical equation, the ordered reaction steps and the conclusion — and a student then runs that experiment in the browser by dragging the right tool or chemical onto the right part of the apparatus. Each step is checked, so a student cannot skip ahead or pour a chemical into the wrong vessel.

![Landing page](docs/screenshots/01-landing-page.jpg)

## What it does

**Teacher mode.** Building an experiment is a six-step flow:

1. Define the experiment: name, description, objective and an image.
2. Collect the required tools and equipment from the lab's tool library (stand, retort, glass bowl, Bunsen burner, flask, burette, cork, ice, and so on).
3. Select the chemical substances the experiment uses.
4. Write the chemical equation, with its inputs, outputs and an optional catalyst.
5. Define the reaction steps, each one built as a command: a verb plus attributes, for example `Measure 50 g OF KNO₃ IN Test tube`.
6. Give the observation and the conclusion the student should reach.

**Student mode.** The student picks a subject (Physics, Chemistry, Biology, Geology, Astronomy), then a chemistry branch (Analytical, Physical, Organic, Non-organic), then an experiment, and presses Play. Inside the experiment the student sees the tools, the chemicals, the apparatus and the ordered steps, and assembles the apparatus by dragging each item onto the correct vessel: the retort, the glass bowl or the flask.

| | |
|---|---|
| ![The subject map](docs/screenshots/02-sciences-subjects.jpg) | ![Analytical Chemistry](docs/screenshots/03-analytical-chemistry.jpg) |
| The subject map | Analytical Chemistry: Concentration, Beer's Law Lab, Acid-Base Solutions and Potassium Nitrate, each with Info and Play |
| ![Tools of an experiment](docs/screenshots/04-teacher-tools.jpg) | ![Steps of an experiment](docs/screenshots/05-teacher-steps.jpg) |
| Choosing the apparatus (teacher mode) | Defining the reaction steps (teacher mode) |
| ![Potassium nitrate experiment](docs/screenshots/06-student-potassium-nitrate.jpg) | ![Beer's Law simulation](docs/screenshots/09-demo-simulation.jpg) |
| The potassium nitrate experiment (student mode) | The Beer's Law simulation |

Screens 02 to 06 come from the project report. The Beer's Law frame above, and the two images under [Recorded demo](#recorded-demo) at the end, are frames from a recording of the platform running.

## What is in this repository

| Path | What it is |
|---|---|
| `Student-Mode/react-app/` | The student-mode app: React 19, TypeScript and Vite, with drag and drop built on the browser's native HTML5 drag events. It runs one experiment, the preparation of potassium nitrate, as a state machine over its eight steps, with a student/robot mode switch. |
| `Student-Mode/react-app/src/Upload/` | The teacher-side "Experiment" screen with image upload, written as a component but not mounted in the app. |
| `Design/` | The Adobe XD design exported as screens: home pages for teacher and student, sign up and login, the science map, the chemistry and physics sections, per-grade experiment, chemical and tool palettes, formula and simulation screens. |
| `Graduation Project.xd`, also under `Design/` and `Graduation Project/` | The editable Adobe XD prototype, three identical copies. |
| `Teacher-Mode/react/myapp` | An empty submodule reference. The teacher-mode source is not stored in this repository. |
| `Simulation/final-project/` | A Create React App scaffold for the simulation module. It has no app code yet. |
| `Steps/` | Placeholder for experiment step assets. |
| `Student-Mode/react-app/src/*.PY` | Standalone Python scripts from coursework: BFS, DFS and uniform-cost search with lab variants, a lexical analyzer, three-address code and quadruples. They are not imported by the app. |

## Stack

In the student app here: React 19, TypeScript, Vite and CSS. Drag and drop uses the native HTML5 drag events; `react-dnd` and `framer-motion` are declared in `package.json` but not imported anywhere yet.

In the platform as a whole, as documented in the report: React with HTML, CSS, Bootstrap and JavaScript on the front end; a Node.js and Express REST API (tools, parameters, equations, experiments, commands, courses, experiment images) with MongoDB and Mongoose on the back end; Adobe XD for the interface design.

## Run the student app

```bash
cd Student-Mode/react-app
npm install
npm run dev
```

Then open the URL Vite prints, by default `http://localhost:5173`. The tool and chemical images are served from `public/images/`.

## Scope

- Student mode: one experiment implemented, the preparation of potassium nitrate, in eight steps. The experiment state lives in React memory only: no accounts, no backend, no saved progress. The Back and Save buttons have no handlers yet.
- Teacher mode and the other experiments in the screens above belong to the wider platform documented in the report. Their source is not in this repository.
- Physics, biology, geology and astronomy are categories in the design; no experiments are implemented for them.

## The report, the demo and the rest of the source

The written report and the full platform source (teacher mode, the Node and Express API, the MongoDB models) are not published here. The report and a recorded demo of the platform are available on request.

## Team

A graduation project by eight students of the Computer and Systems Engineering Department, Al-Azhar University, supervised by Prof. Dr. Shehab Gamal El-Din.

## Recorded demo

![The platform running](docs/screenshots/07-demo-landing.jpg)

![The student app running](docs/screenshots/08-demo-student-app.jpg)
