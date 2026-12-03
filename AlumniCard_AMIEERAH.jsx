// Alumni Card Component - AMIEERAH UG22CSC1009 - C1 C5 A8
import React from 'react';
import '../css/amieerah_accessibility.css';

const AlumniCard = ({ alumni }) => {
  return (
    <article className="alumni-card" aria-label={`Alumni ${alumni.name}`}>
      <img 
        src={alumni.photo} 
        alt={`${alumni.name} profile photo`}
        loading="lazy"
      />
      <div>
        <h3>{alumni.name}</h3>
        <p>Batch: {alumni.batch}</p>
        <p>Dept: {alumni.department}</p>
        <button aria-label={`View ${alumni.name} profile`}>
          View Profile
        </button>
      </div>
    </article>
  );
};

export default AlumniCard;
// Created by AMIEERAH (UG22CSC1009) - Group 11 Topic 9
