import React, { useState } from 'react';

function TableComparePage() {
  const [rows, setRows] = useState([{ name: '', description: '' }]);
  const [image1, setImage1] = useState(null);
  const [image2, setImage2] = useState(null);
  const [result, setResult] = useState(null);

  const handleImageChange = (e, setImage) => {
    if (e.target.files && e.target.files[0]) {
      setImage(e.target.files[0]);
    }
  };

  const handleRowChange = (index, field, value) => {
    const newRows = [...rows];
    newRows[index][field] = value;
    setRows(newRows);
  };

  const addRow = () => {
    setRows([...rows, { name: '', description: '' }]);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    const formData = new FormData();
    if (image1) formData.append('image1', image1);
    if (image2) formData.append('image2', image2);
    const validRows = rows.filter(row => row.name.trim() && row.description.trim());
    formData.append('rows', JSON.stringify(validRows));
    try {
      const response = await fetch('http://localhost:5000/api/compare', {
        method: 'POST',
        body: formData,
      });
      if (response.ok) {
        const data = await response.json();
        setResult(data.result);
        alert('Submitted successfully!');
      } else {
        alert('Submission failed.');
      }
    } catch (err) {
      alert('Error submitting data: ' + (err.message || JSON.stringify(err)));
    }
  };

  const canSubmit = Boolean(image1 && image2 && rows.some(row => row.name.trim() || row.description.trim()));

  // Helper to clean and format result
  function formatResult(result) {
    if (typeof result === 'string') {
      // Remove wrapping backticks and trim
      let cleaned = result.trim();
      if (cleaned.startsWith('```json')) cleaned = cleaned.replace(/^```json/, '').replace(/```$/, '').trim();
      else if (cleaned.startsWith('```')) cleaned = cleaned.replace(/^```/, '').replace(/```$/, '').trim();
      // Try to parse JSON
      try {
        return <pre style={{ whiteSpace: 'pre-wrap', wordBreak: 'break-word' }}>{JSON.stringify(JSON.parse(cleaned), null, 2)}</pre>;
      } catch {
        // Replace escaped newlines with real newlines
        cleaned = cleaned.replace(/\\n/g, '\n');
        return <pre style={{ whiteSpace: 'pre-wrap', wordBreak: 'break-word' }}>{cleaned}</pre>;
      }
    }
    // If already an object
    return <pre style={{ whiteSpace: 'pre-wrap', wordBreak: 'break-word' }}>{JSON.stringify(result, null, 2)}</pre>;
  }

  return (
    <div style={{ maxWidth: 700, margin: '2rem auto', padding: '2rem', background: '#fff', borderRadius: 8, boxShadow: '0 2px 8px rgba(0,0,0,0.1)' }}>
      <h2>Table Compare</h2>
      <div style={{ display: 'flex', gap: '2rem', marginBottom: '2rem' }}>
        <div>
          <label>Submit Image 1:</label><br />
          <input type="file" accept="image/*" onChange={e => handleImageChange(e, setImage1)} />
          {image1 && <div style={{ marginTop: 8 }}><img src={URL.createObjectURL(image1)} alt="Preview 1" style={{ maxWidth: 150, maxHeight: 150 }} /></div>}
        </div>
        <div>
          <label>Submit Image 2:</label><br />
          <input type="file" accept="image/*" onChange={e => handleImageChange(e, setImage2)} />
          {image2 && <div style={{ marginTop: 8 }}><img src={URL.createObjectURL(image2)} alt="Preview 2" style={{ maxWidth: 150, maxHeight: 150 }} /></div>}
        </div>
      </div>
      <form onSubmit={handleSubmit}>
        <table style={{ width: '100%', borderCollapse: 'collapse' }}>
          <thead>
            <tr>
              <th style={{ textAlign: 'left', padding: '8px', borderBottom: '1px solid #ccc' }}>Name</th>
              <th style={{ textAlign: 'left', padding: '8px', borderBottom: '1px solid #ccc' }}>Description</th>
            </tr>
          </thead>
          <tbody>
            {rows.map((row, idx) => (
              <tr key={idx}>
                <td style={{ padding: '8px', borderBottom: '1px solid #eee' }}>
                  <input
                    type="text"
                    value={row.name}
                    onChange={e => handleRowChange(idx, 'name', e.target.value)}
                    style={{ width: '100%' }}
                  />
                </td>
                <td style={{ padding: '8px', borderBottom: '1px solid #eee' }}>
                  <input
                    type="text"
                    value={row.description}
                    onChange={e => handleRowChange(idx, 'description', e.target.value)}
                    style={{ width: '100%' }}
                  />
                </td>
              </tr>
            ))}
          </tbody>
        </table>
        <div style={{ display: 'flex', gap: '1rem', marginTop: '1rem' }}>
          <button type="button" onClick={addRow} style={{ padding: '0.5rem 1rem', borderRadius: 4, border: 'none', background: '#1976d2', color: '#fff', cursor: 'pointer' }}>
            Add Row
          </button>
          <button type="submit" disabled={!canSubmit} style={{ padding: '0.5rem 1rem', borderRadius: 4, border: 'none', background: canSubmit ? '#43a047' : '#aaa', color: '#fff', cursor: canSubmit ? 'pointer' : 'not-allowed' }}>
            Submit
          </button>
        </div>
      </form>
      {result && (
        <div style={{ marginTop: '2rem', padding: '1rem', background: '#f6f8fa', borderRadius: 6 }}>
          <h3>Comparison Result</h3>
          {formatResult(result)}
        </div>
      )}
    </div>
  );
}

export default TableComparePage;
