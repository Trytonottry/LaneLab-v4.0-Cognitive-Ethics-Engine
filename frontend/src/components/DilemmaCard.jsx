import React from 'react';

const DilemmaCard = ({ dilemma }) => {
  return (
    <div className="dilemma-card">
      <h3>{dilemma.title}</h3>
      <p>{dilemma.description}</p>
      <ul>
        {dilemma.options?.map((opt, i) => (
          <li key={i}>{opt}</li>
        ))}
      </ul>
      <small>Harm: {dilemma.harm_score}</small>
    </div>
  );
};