import React, { useState, useEffect } from 'react';
import { Container, Row, Col, Card, Button, Form, Tab, Tabs, Table, Badge, Modal } from 'react-bootstrap';
import axios from 'axios';
import { useNotify } from '../contexts/NotificationContext';

const RecruiterDashboard = () => {
  const [jobs, setJobs] = useState([]);
  const [applications, setApplications] = useState({});
  const [showJobModal, setShowJobModal] = useState(false);
  const [recommendedCandidates, setRecommendedCandidates] = useState({});
  const [editJob, setEditJob] = useState(null);
  const [showEditModal, setShowEditModal] = useState(false);
  const [selectedJobForApplications, setSelectedJobForApplications] = useState(null);
  const [showApplicationsModal, setShowApplicationsModal] = useState(false);

  const { notify } = useNotify();

  useEffect(() => {
    fetchJobs();
  }, []);

  const fetchJobs = async () => {
    try {
      const response = await axios.get('http://localhost:5000/api/recruiter/jobs');
      setJobs(response.data);
      
      // Fetch applications for each job
      response.data.forEach(job => {
        fetchApplications(job.id);
        fetchRecommendedCandidates(job.id);
      });
    } catch (error) {
      console.error('Error fetching jobs:', error);
    }
  };

  const fetchApplications = async (jobId) => {
    try {
      const response = await axios.get(`http://localhost:5000/api/recruiter/jobs/${jobId}/applications`);
      setApplications(prev => ({
        ...prev,
        [jobId]: response.data
      }));
    } catch (error) {
      console.error('Error fetching applications:', error);
    }
  };

  const fetchRecommendedCandidates = async (jobId) => {
    try {
      const response = await axios.get(`http://localhost:5000/api/recruiter/jobs/${jobId}/recommended-candidates`);
      setRecommendedCandidates(prev => ({
        ...prev,
        [jobId]: response.data
      }));
    } catch (error) {
      console.error('Error fetching candidates:', error);
    }
  };

  const handlePostJob = async (e) => {
    e.preventDefault();
    const formData = new FormData(e.target);
    
    try {
      await axios.post('http://localhost:5000/api/jobs', {
        title: formData.get('title'),
        description: formData.get('description'),
        required_skills: formData.get('required_skills'),
        job_type: formData.get('job_type'),
        location: formData.get('location'),
        salary_range: formData.get('salary_range'),
        application_deadline: formData.get('application_deadline')
      });
      
      notify('Job posted successfully!', 'success');
      setShowJobModal(false);
      fetchJobs();
    } catch (error) {
      const msg = error.response?.data?.error || error.message || 'Error posting job';
      notify(msg, 'danger');
    }
  };

  const openEditJob = (job) => {
    setEditJob(job);
    setShowEditModal(true);
  };

  const handleEditJob = async (e) => {
    e.preventDefault();
    if (!editJob) return;
    const formData = new FormData(e.target);
    try {
      await axios.put(`http://localhost:5000/api/jobs/${editJob.id}`, {
        title: formData.get('title'),
        description: formData.get('description'),
        required_skills: formData.get('required_skills'),
        job_type: formData.get('job_type'),
        location: formData.get('location'),
        salary_range: formData.get('salary_range'),
        application_deadline: formData.get('application_deadline')
      });
      notify('Job updated successfully!', 'success');
      setShowEditModal(false);
      setEditJob(null);
      fetchJobs();
    } catch (error) {
      notify(error.response?.data?.error || 'Error updating job', 'danger');
    }
  };

  const handleDeleteJob = async (jobId) => {
    if (!window.confirm('Delete this job?')) return;
    try {
      await axios.delete(`http://localhost:5000/api/jobs/${jobId}`);
      notify('Job deleted', 'success');
      fetchJobs();
    } catch (error) {
      notify(error.response?.data?.error || 'Error deleting job', 'danger');
    }
  };

  const updateApplicationStatus = async (applicationId, status) => {
    try {
      await axios.put(`http://localhost:5000/api/applications/${applicationId}`, {
        status: status
      });
      notify('Application status updated!', 'success');
      // Refresh applications
      jobs.forEach(job => fetchApplications(job.id));
    } catch (error) {
      notify(error.response?.data?.error || 'Error updating application', 'danger');
    }
  };

  return (
    <Container className="mt-4">
      <div className="d-flex justify-content-between align-items-center mb-4">
        <h2>Recruiter Dashboard</h2>
        <Button variant="primary" onClick={() => setShowJobModal(true)}>
          Post New Job
        </Button>
      </div>

      <Tabs defaultActiveKey="jobs" className="mb-3">
        <Tab eventKey="jobs" title="My Job Postings">
          <Row>
            {jobs.map(job => (
              <Col md={6} key={job.id} className="mb-3">
                <Card>
                  <Card.Body>
                    <Card.Title>{job.title}</Card.Title>
                    <Card.Subtitle className="mb-2 text-muted">
                      {job.job_type} • {job.location} • {job.salary_range}
                    </Card.Subtitle>
                    <Card.Text>{job.description.substring(0, 100)}...</Card.Text>
                    
                    <div className="mb-2">
                      <strong>Required Skills:</strong>
                      <div>
                        {job.required_skills.split(',').map(skill => (
                          <Badge bg="secondary" className="me-1" key={skill.trim()}>
                            {skill.trim()}
                          </Badge>
                        ))}
                      </div>
                    </div>

                    <div className="d-flex justify-content-between align-items-center">
                      <span>
                        <strong>Applications:</strong> {applications[job.id]?.length || 0}
                      </span>
                      <div>
                        <Button 
                          variant="outline-secondary" 
                          size="sm"
                          className="me-2"
                          onClick={() => openEditJob(job)}
                        >
                          Edit
                        </Button>
                        <Button 
                          variant="outline-danger" 
                          size="sm"
                          className="me-2"
                          onClick={() => handleDeleteJob(job.id)}
                        >
                          Delete
                        </Button>
                        <Button 
                          variant="outline-primary" 
                          size="sm"
                          onClick={() => {
                            setSelectedJobForApplications(job);
                            fetchApplications(job.id);
                            setShowApplicationsModal(true);
                          }}
                        >
                          View Applications ({applications[job.id]?.length || 0})
                        </Button>
                      </div>
                    </div>

                    {/* Applications for this job */}
                    {applications[job.id] && (
                      <div className="mt-3">
                        <h6>Applications:</h6>
                        {applications[job.id].map(app => (
                          <div key={app.id} className="border p-2 mb-2 rounded">
                            <div className="d-flex justify-content-between">
                              <strong>{app.student_name}</strong>
                              <Badge bg={
                                app.status === 'applied' ? 'warning' :
                                app.status === 'shortlisted' ? 'success' :
                                'danger'
                              }>
                                {app.status}
                              </Badge>
                            </div>
                            <div>Match: {app.match_score}%</div>
                            <div className="mt-2">
                              <Button 
                                size="sm" 
                                variant="outline-success"
                                onClick={() => updateApplicationStatus(app.id, 'shortlisted')}
                                disabled={app.status === 'shortlisted'}
                              >
                                Shortlist
                              </Button>
                              <Button 
                                size="sm" 
                                variant="outline-danger" 
                                className="ms-1"
                                onClick={() => updateApplicationStatus(app.id, 'rejected')}
                                disabled={app.status === 'rejected'}
                              >
                                Reject
                              </Button>
                            </div>
                          </div>
                        ))}
                      </div>
                    )}

                    {/* Recommended Candidates */}
                    {recommendedCandidates[job.id] && (
                      <div className="mt-3">
                        <h6>Recommended Candidates:</h6>
                        {recommendedCandidates[job.id].map(candidate => (
                          <div key={candidate.student.id} className="border p-2 mb-2 rounded">
                            <div className="d-flex justify-content-between">
                              <strong>{candidate.student.full_name}</strong>
                              <Badge bg="info">{candidate.match_score}% Match</Badge>
                            </div>
                            <div>{candidate.student.university}</div>
                            <div className="mt-1">
                              {candidate.matching_skills.map(skill => (
                                <Badge bg="success" className="me-1" key={skill}>
                                  {skill}
                                </Badge>
                              ))}
                            </div>
                          </div>
                        ))}
                      </div>
                    )}
                  </Card.Body>
                </Card>
              </Col>
            ))}
          </Row>
        </Tab>

        <Tab eventKey="analytics" title="Analytics">
          <Row>
            <Col md={4}>
              <Card className="text-center">
                <Card.Body>
                  <Card.Title>Total Jobs</Card.Title>
                  <h3>{jobs.length}</h3>
                </Card.Body>
              </Card>
            </Col>
            <Col md={4}>
              <Card className="text-center">
                <Card.Body>
                  <Card.Title>Total Applications</Card.Title>
                  <h3>{Object.values(applications).flat().length}</h3>
                </Card.Body>
              </Card>
            </Col>
            <Col md={4}>
              <Card className="text-center">
                <Card.Body>
                  <Card.Title>Average Match Rate</Card.Title>
                  <h3>
                    {Object.values(recommendedCandidates).flat().reduce((acc, candidate) => 
                      acc + candidate.match_score, 0) / Object.values(recommendedCandidates).flat().length || 0}%
                  </h3>
                </Card.Body>
              </Card>
            </Col>
          </Row>
        </Tab>
      </Tabs>

      {/* Post Job Modal */}
      <Modal show={showJobModal} onHide={() => setShowJobModal(false)} size="lg">
        <Modal.Header closeButton>
          <Modal.Title>Post New Job</Modal.Title>
        </Modal.Header>
        <Form onSubmit={handlePostJob}>
          <Modal.Body>
            <Row>
              <Col md={6}>
                <Form.Group className="mb-3">
                  <Form.Label>Job Title *</Form.Label>
                  <Form.Control type="text" name="title" required />
                </Form.Group>
              </Col>
              <Col md={6}>
                <Form.Group className="mb-3">
                  <Form.Label>Job Type *</Form.Label>
                  <Form.Select name="job_type" required>
                    <option value="">Select...</option>
                    <option value="Full-time">Full-time</option>
                    <option value="Part-time">Part-time</option>
                    <option value="Internship">Internship</option>
                    <option value="Contract">Contract</option>
                  </Form.Select>
                </Form.Group>
              </Col>
            </Row>

            <Form.Group className="mb-3">
              <Form.Label>Job Description *</Form.Label>
              <Form.Control as="textarea" rows={4} name="description" required />
            </Form.Group>

            <Form.Group className="mb-3">
              <Form.Label>Required Skills (comma separated) *</Form.Label>
              <Form.Control 
                type="text" 
                name="required_skills" 
                placeholder="Python, React, SQL, Machine Learning..." 
                required 
              />
            </Form.Group>

            <Row>
              <Col md={6}>
                <Form.Group className="mb-3">
                  <Form.Label>Location</Form.Label>
                  <Form.Control type="text" name="location" />
                </Form.Group>
              </Col>
              <Col md={6}>
                <Form.Group className="mb-3">
                  <Form.Label>Salary Range</Form.Label>
                  <Form.Control type="text" name="salary_range" placeholder="₹8L - ₹12L" />
                </Form.Group>
              </Col>
            </Row>

            <Form.Group className="mb-3">
              <Form.Label>Application Deadline</Form.Label>
              <Form.Control type="date" name="application_deadline" />
            </Form.Group>
          </Modal.Body>
          <Modal.Footer>
            <Button variant="secondary" onClick={() => setShowJobModal(false)}>
              Cancel
            </Button>
            <Button variant="primary" type="submit">
              Post Job
            </Button>
          </Modal.Footer>
        </Form>
      </Modal>

      {/* Edit Job Modal */}
      <Modal show={showEditModal} onHide={() => setShowEditModal(false)} size="lg">
        <Modal.Header closeButton>
          <Modal.Title>Edit Job</Modal.Title>
        </Modal.Header>
        {editJob && (
          <Form onSubmit={handleEditJob}>
            <Modal.Body>
              <Row>
                <Col md={6}>
                  <Form.Group className="mb-3">
                    <Form.Label>Job Title *</Form.Label>
                    <Form.Control type="text" name="title" defaultValue={editJob.title} required />
                  </Form.Group>
                </Col>
                <Col md={6}>
                  <Form.Group className="mb-3">
                    <Form.Label>Job Type *</Form.Label>
                    <Form.Select name="job_type" defaultValue={editJob.job_type} required>
                      <option value="Full-time">Full-time</option>
                      <option value="Part-time">Part-time</option>
                      <option value="Internship">Internship</option>
                      <option value="Contract">Contract</option>
                    </Form.Select>
                  </Form.Group>
                </Col>
              </Row>

              <Form.Group className="mb-3">
                <Form.Label>Job Description *</Form.Label>
                <Form.Control as="textarea" rows={4} name="description" defaultValue={editJob.description} required />
              </Form.Group>

              <Form.Group className="mb-3">
                <Form.Label>Required Skills (comma separated) *</Form.Label>
                <Form.Control 
                  type="text" 
                  name="required_skills" 
                  defaultValue={editJob.required_skills}
                  required 
                />
              </Form.Group>

              <Row>
                <Col md={6}>
                  <Form.Group className="mb-3">
                    <Form.Label>Location</Form.Label>
                    <Form.Control type="text" name="location" defaultValue={editJob.location} />
                  </Form.Group>
                </Col>
                <Col md={6}>
                  <Form.Group className="mb-3">
                    <Form.Label>Salary Range</Form.Label>
                    <Form.Control type="text" name="salary_range" defaultValue={editJob.salary_range} />
                  </Form.Group>
                </Col>
              </Row>

              <Form.Group className="mb-3">
                <Form.Label>Application Deadline</Form.Label>
                <Form.Control type="date" name="application_deadline" defaultValue={editJob.application_deadline?.split('T')[0]} />
              </Form.Group>
            </Modal.Body>
            <Modal.Footer>
              <Button variant="secondary" onClick={() => setShowEditModal(false)}>
                Cancel
              </Button>
              <Button variant="primary" type="submit">
                Save Changes
              </Button>
            </Modal.Footer>
          </Form>
        )}
      </Modal>

      {/* View Applications Modal */}
      <Modal show={showApplicationsModal} onHide={() => setShowApplicationsModal(false)} size="lg">
        <Modal.Header closeButton>
          <Modal.Title>
            Applications for {selectedJobForApplications?.title}
          </Modal.Title>
        </Modal.Header>
        <Modal.Body>
          {applications[selectedJobForApplications?.id]?.length > 0 ? (
            <div>
              {applications[selectedJobForApplications?.id].map(app => (
                <div key={app.id} className="border p-3 mb-3 rounded">
                  <div className="d-flex justify-content-between align-items-start">
                    <div>
                      <h6 className="mb-1">{app.student_name}</h6>
                      <small className="text-muted">Match Score: {app.match_score}%</small>
                    </div>
                    <Badge bg={
                      app.status === 'applied' ? 'warning' :
                      app.status === 'shortlisted' ? 'success' :
                      app.status === 'rejected' ? 'danger' : 'secondary'
                    }>
                      {app.status}
                    </Badge>
                  </div>
                  
                  {app.cover_letter && (
                    <div className="mt-2">
                      <small><strong>Cover Letter:</strong> {app.cover_letter}</small>
                    </div>
                  )}

                  {app.resume_url && (
                    <div className="mt-2">
                      <Button 
                        size="sm" 
                        variant="outline-info"
                        onClick={() => window.open(`/api/uploads/${app.resume_url}`, '_blank')}
                      >
                        View Resume
                      </Button>
                    </div>
                  )}

                  <div className="mt-3">
                    <Button 
                      size="sm" 
                      variant="outline-success"
                      onClick={() => updateApplicationStatus(app.id, 'shortlisted')}
                      disabled={app.status === 'shortlisted'}
                      className="me-2"
                    >
                      Shortlist
                    </Button>
                    <Button 
                      size="sm" 
                      variant="outline-danger"
                      onClick={() => updateApplicationStatus(app.id, 'rejected')}
                      disabled={app.status === 'rejected'}
                    >
                      Reject
                    </Button>
                  </div>
                </div>
              ))}
            </div>
          ) : (
            <div className="text-center py-4">
              <h5 className="text-muted">0 Applications</h5>
              <p className="text-muted">No applications received yet for this job.</p>
            </div>
          )}
        </Modal.Body>
        <Modal.Footer>
          <Button variant="secondary" onClick={() => setShowApplicationsModal(false)}>
            Close
          </Button>
        </Modal.Footer>
      </Modal>
    </Container>
  );
};

export default RecruiterDashboard;