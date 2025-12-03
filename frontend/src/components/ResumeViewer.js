import React from 'react';
import { Card, Button } from 'react-bootstrap';
import API_BASE_URL from '../api';

const ResumeViewer = ({ resumeUrl, onDownload }) => {
  if (!resumeUrl) return null;

  const handleDownload = () => {
    // Extract filename from URL
    const filename = resumeUrl.split('/').pop();
    window.open(`${API_BASE_URL}/uploads/${filename}`, '_blank');
  };

  return (
    <Card className="mt-3">
      <Card.Header>
        <h6 className="mb-0">Uploaded Resume</h6>
      </Card.Header>
      <Card.Body>
        <p className="text-muted small mb-2">{resumeUrl}</p>
        <Button variant="outline-primary" size="sm" onClick={handleDownload}>
          View Resume
        </Button>
      </Card.Body>
    </Card>
  );
};

export default ResumeViewer;