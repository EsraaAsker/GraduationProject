import React, { useState } from 'react';
import './PotassiumNitrateExperiment.css';

interface Tool {
  name: string;
  image: string;
}

interface Chemical {
  name: string;
  image: string;
}

const tools: Tool[] = [
  { name: 'Stand', image: '/images/1.png' },
  { name: 'Retort', image: '/images/2.png' },
  { name: 'Glass bowl', image: '/images/3.png' },
  { name: 'Bunsen burner', image: '/images/4.png' },
  { name: 'Flask', image: '/images/5.png' },
  { name: 'Ice', image: '/images/6.png' },
];

const chemicals: Chemical[] = [
  { name: 'KNO₃', image: '/images/1-.png' },
  { name: 'H₂SO₄', image: '/images/2-.png' },
  { name: 'HNO₃', image: '/images/3-.png' },
];

const experimentSteps = [
  'Measure 50 g OF KNO₃ IN Test tube.',
  'Pour Test tube INTO Retort.',
  'Measure 30 g OF H₂SO₄ IN Test tube.',
  'Pour Ice INTO Retort.',
  'Pour Ice INTO Glass bowl.',
  'Insert Flask INTO Glass bowl.',
  'Insert the nozzle of the retort INTO Flask.',
  'Heat Retort BY Bunsen burner IN 100 c.',
];

const stepMappings = [
  { item: 'KNO₃', target: 'retort' },
  { item: 'Retort', target: 'retort' },
  { item: 'H₂SO₄', target: 'retort' },
  { item: 'Ice', target: 'retort' },
  { item: 'Ice', target: 'bowl' },
  { item: 'Flask', target: 'bowl' },
  { item: 'Retort', target: 'flask' },
  { item: 'Bunsen burner', target: 'retort' },
];

const PotassiumNitrateExperiment: React.FC = () => {
  const [mode, setMode] = useState<'student' | 'robot'>('student');
  const [currentStepIndex, setCurrentStepIndex] = useState(0);
  const [retortItems, setRetortItems] = useState<string[]>([]);
  const [bowlItems, setBowlItems] = useState<string[]>([]);
  const [flaskItems, setFlaskItems] = useState<string[]>([]);
  const [highlightedStep, setHighlightedStep] = useState<number | null>(null);

  const handleDrop = (e: React.DragEvent<HTMLDivElement>, target: string) => {
    e.preventDefault();
    const name = e.dataTransfer.getData('name');
    const expected = stepMappings[currentStepIndex];

    if (expected && expected.item === name && expected.target === target) {
      if (target === 'retort') setRetortItems(prev => [...prev, name]);
      if (target === 'bowl') setBowlItems(prev => [...prev, name]);
      if (target === 'flask') setFlaskItems(prev => [...prev, name]);
      setHighlightedStep(currentStepIndex);
      setCurrentStepIndex(prev => prev + 1);
    }
  };

  const handleDragStart = (e: React.DragEvent<HTMLDivElement>, name: string) => {
    e.dataTransfer.setData('name', name);
  };

  return (
    <div className="experiment-layout">
      <div className="left-panel">
        <div className="mode-switch">
          <img src="/images/Group 910.png" alt="Robot" onClick={() => setMode('robot')} className={mode === 'robot' ? 'active' : ''} />
          <img src="/images/Group 912.png" alt="Student" onClick={() => setMode('student')} className={mode === 'student' ? 'active' : ''} />
        </div>

        <div className="tools-box">
          <h3>Tools</h3>
          <div className="grid">
            {tools.map((tool, index) => (
              <div
                className="tool-item"
                key={index}
                draggable
                onDragStart={(e) => handleDragStart(e, tool.name)}
              >
                <img src={tool.image} alt={tool.name} />
                <p>{tool.name}</p>
              </div>
            ))}
          </div>
        </div>

        <div className="chemicals-box">
          <h3>Chemicals</h3>
          <div className="grid">
            {chemicals.map((chem, index) => (
              <div
                className="tool-item"
                key={index}
                draggable
                onDragStart={(e) => handleDragStart(e, chem.name)}
              >
                <img src={chem.image} alt={chem.name} />
                <p>{chem.name}</p>
              </div>
            ))}
          </div>
        </div>
      </div>

      <div className="center-panel">
        <div className="device-box">
          <h2 className="device-title">Potassium Nitrate Experiment</h2>
          <div className="device-content">
            <div className="device-container">
              <img src="/images/Device.png" alt="Device Diagram" className="device-image" />
              <div className="drop-section retort" onDrop={(e) => handleDrop(e, 'retort')} onDragOver={(e) => e.preventDefault()}>
                {retortItems.map((item, i) => (
                  <div key={i} className="dropped-label">{item}</div>
                ))}
              </div>
              <div className="drop-section bowl" onDrop={(e) => handleDrop(e, 'bowl')} onDragOver={(e) => e.preventDefault()}>
                {bowlItems.map((item, i) => (
                  <div key={i} className="dropped-label">{item}</div>
                ))}
              </div>
              <div className="drop-section flask" onDrop={(e) => handleDrop(e, 'flask')} onDragOver={(e) => e.preventDefault()}>
                {flaskItems.map((item, i) => (
                  <div key={i} className="dropped-label">{item}</div>
                ))}
              </div>
            </div>
            <div className="steps-box">
              <h3>Experiment Steps</h3>
              <ol>
                {experimentSteps.map((step, index) => (
                  <li key={index} className={index === highlightedStep ? 'highlight' : ''}>
                    <span className="step-index">{index + 1}-</span>{' '}
                    <span dangerouslySetInnerHTML={{ __html: formatStepText(step) }} />
                  </li>
                ))}
              </ol>
            </div>
          </div>
        </div>
        <div className="control-buttons bottom-right">
          <button className="back">Back</button>
          <button className="save">Save</button>
        </div>
        <p className="drag-text">Drag and drop items into device sections</p>
      </div>
    </div>
  );
};

function formatStepText(text: string): string {
  return text
    .replace(/(Measure \d+ g OF \w+ IN Test tube)/gi, '<span class="green">$1</span>')
    .replace(/(Pour \w+ INTO Retort)/gi, '<span class="blue">$1</span>')
    .replace(/(Pour Ice INTO Glass bowl)/gi, '<span class="green">$1</span>')
    .replace(/(Insert Flask INTO Glass bowl)/gi, '<span class="green">$1</span>')
    .replace(/(Insert the nozzle of the retort INTO Flask)/gi, '<span class="orange">$1</span>')
    .replace(/(Heat Retort BY Bunsen burner IN \d+ c)/gi, '<span class="red">$1</span>');
}

export default PotassiumNitrateExperiment;


