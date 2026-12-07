# Graduation Project: Virtual Science Lab

A virtual lab platform for school science classes. Teachers design an experiment as an ordered list of steps, and students carry those steps out themselves in the browser by dragging the right tool or chemical onto the right vessel, with the app checking each step before it moves on.

The repository holds the interface design, the working student-side app, and the algorithm material that the platform was built around.

## What is in here

| Folder | Contents |
|---|---|
| `Design/` | Adobe XD prototype and exported screens: home pages for student and teacher, sign up, login, science, chemistry and physics sections, each with per-grade experiment, chemical and tool palettes, formula and simulation screens. |
| `Student-Mode/react-app/` | The working app: React 19, TypeScript and Vite. |
| `Student-Mode/react-app/src/*.PY` | Standalone Python implementations of the algorithms behind the computer-science material: BFS, DFS and uniform-cost search (with lab variants), a lexical analyzer, three-address code and quadruples. |
| `Simulation/final-project/` | Early Create React App scaffold for the simulation module, kept as a starting point. It has no app code yet. |
| `Steps/` | Placeholder for experiment step assets. |
| `Graduation Project.xd` | Copies of the prototype, kept at the repository root and under `Design/`. |

## The student app

The implemented experiment is the preparation of potassium nitrate, and the app models it as a state machine over eight ordered steps:

1. Measure 50 g of KNO₃ in a test tube, then pour it into the retort.
2. Measure 30 g of H₂SO₄ in a test tube, then pour it into the retort.
3. Pour ice into the retort and into the glass bowl.
4. Insert the flask into the glass bowl.
5. Insert the nozzle of the retort into the flask.
6. Heat the retort with the Bunsen burner at 100 °C.

The screen is split into a tool and chemical palette, a step list, and a bench with three vessels (retort, glass bowl, flask). Dragging an item onto a vessel is accepted only when it matches the current step, so a student cannot skip ahead or put a chemical in the wrong container. A step counter, per-step highlighting and a student/robot mode switch drive the same state.

Experiment state is held in React state and lives in memory only: there is no backend, no accounts and no saved progress.

## Run the student app

```bash
cd Student-Mode/react-app
npm install
npm run dev
```

Then open the local URL that Vite prints (by default `http://localhost:5173`). The tool and chemical images are served from `public/images/`.

## Status

- Student mode: implemented for one chemistry experiment.
- Teacher mode and the physics experiments: designed in the prototype, not implemented.
- The algorithm scripts are standalone and are not imported by the app.
