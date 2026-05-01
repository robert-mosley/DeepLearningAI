const form = document.getElementById('upload-form');
const resultElement = document.getElementById('result');

function renderResult(message, status = 'info') {
  const statusLabel = document.createElement('div');
  statusLabel.className = `status${status === 'error' ? ' error' : ''}`;
  statusLabel.textContent = message;

  resultElement.innerHTML = '';
  resultElement.appendChild(statusLabel);
}

function renderEvaluation(results) {
  const summary = document.createElement('div');
  summary.className = 'summary';

  const accuracy = document.createElement('div');
  accuracy.innerHTML = `<strong>Accuracy:</strong> ${(results.accuracy * 100).toFixed(2)}%`;
  summary.appendChild(accuracy);

  const failureCount = document.createElement('div');
  failureCount.innerHTML = `<strong>Failures:</strong> ${results.failures.length}`;
  summary.appendChild(failureCount);

  resultElement.innerHTML = '';
  resultElement.appendChild(statusLabel('Evaluation complete'));
  resultElement.appendChild(summary);

  if (results.failures.length > 0) {
    const failures = document.createElement('div');
    failures.className = 'failures';
    failures.innerHTML = `<strong>Failure examples</strong>`;

    const sample = results.failures.slice(0, 5);
    sample.forEach((item, index) => {
      const itemDiv = document.createElement('div');
      itemDiv.className = 'failure-item';
      itemDiv.innerHTML = `<strong>#${index + 1}</strong>: prediction = <code>${item.prediction}</code>, label = <code>${item.label}</code>`;
      failures.appendChild(itemDiv);
    });

    if (results.failures.length > sample.length) {
      const more = document.createElement('div');
      more.style.marginTop = '10px';
      more.style.color = '#475569';
      more.textContent = `Showing ${sample.length} of ${results.failures.length} failures.`;
      failures.appendChild(more);
    }

    resultElement.appendChild(failures);
  }
}

function statusLabel(text) {
  const node = document.createElement('div');
  node.className = 'status';
  node.textContent = text;
  return node;
}

form.addEventListener('submit', async event => {
  event.preventDefault();

  const fileInput = document.getElementById('dataFile');
  if (!fileInput.files || fileInput.files.length === 0) {
    renderResult('Please select a JSON file to upload.', 'error');
    return;
  }

  const file = fileInput.files[0];
  const formData = new FormData();
  formData.append('data_file', file);

  renderResult('Uploading file and evaluating...');

  try {
    const response = await fetch('http://localhost:8000/evaluate', {
      method: 'POST',
      body: formData,
    });

    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.detail || 'Unknown server error');
    }

    renderEvaluation(data.results);
  } catch (error) {
    renderResult(`Error: ${error.message}`, 'error');
  }
});
