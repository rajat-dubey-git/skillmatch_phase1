import React, { useState, useEffect } from 'react';
import { Container, Row, Col, Card, Button, Form, Tab, Tabs, ProgressBar, Badge } from 'react-bootstrap';
import { Grid, Avatar, Card as MuiCard, CardContent as MuiCardContent, CardActions as MuiCardActions, LinearProgress, Stack, Link as MuiLink } from '@mui/material';
import { Box, Paper, Typography, Chip, Divider } from '@mui/material';
import axios from 'axios';
import { useNotify } from '../contexts/NotificationContext';

const StudentDashboard = () => {
  const [profile, setProfile] = useState({});
  const [recommendedJobs, setRecommendedJobs] = useState([]);
  const [activeTab, setActiveTab] = useState('profile');
  const [myApplications, setMyApplications] = useState([]);
  const [appliedJobIds, setAppliedJobIds] = useState(new Set());
  const [applyingJobId, setApplyingJobId] = useState(null);
  const { notify } = useNotify();

  useEffect(() => {
    fetchProfile();
    fetchRecommendedJobs();
    fetchMyApplications();
  }, []);

  const fetchProfile = async () => {
    try {
      const response = await axios.get('http://localhost:5000/api/student/profile');
      setProfile(response.data);
    } catch (error) {
      console.error('Error fetching profile:', error);
    }
  };

  const fetchMyApplications = async () => {
    try {
      const res = await axios.get('http://localhost:5000/api/student/applications');
      setMyApplications(res.data);
      
      // Track which jobs have been applied to
      const appliedIds = new Set(res.data.map(app => app.job_id));
      setAppliedJobIds(appliedIds);
    } catch (e) {
      // no-op
    }
  };

  const fetchRecommendedJobs = async () => {
    try {
      const response = await axios.get('http://localhost:5000/api/student/jobs/recommended');
      setRecommendedJobs(response.data);
    } catch (error) {
      console.error('Error fetching jobs:', error);
    }
  };

  const handleProfileUpdate = async (e) => {
    e.preventDefault();
    const formData = new FormData(e.target);
    
    try {
      await axios.put('http://localhost:5000/api/student/profile', {
        full_name: formData.get('full_name'),
        phone: formData.get('phone'),
        university: formData.get('university'),
        course: formData.get('course'),
        year_of_study: formData.get('year_of_study'),
        cgpa: parseFloat(formData.get('cgpa')),
        skills: formData.get('skills'),
        projects: formData.get('projects'),
        certifications: formData.get('certifications')
      });
      
      notify('success', 'Profile updated successfully!');
      fetchProfile();
    } catch (error) {
      notify('error', error.response?.data?.error || 'Error updating profile');
    }
  };

  const handleResumeUpload = async (e) => {
    e.preventDefault();
    
    // Get the file from the form
    const formData = new FormData(e.target);
    const file = formData.get('resume');
    
    if (!file) {
      notify('warning', 'Please select a file to upload');
      return;
    }

    try {
      const res = await axios.post('http://localhost:5000/api/student/resume', formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
      });
      
      notify('success', 'Resume uploaded successfully');
      
      // If skills were detected, show them
      if (res.data.skills && res.data.skills.length > 0) {
        notify('info', `Detected skills: ${res.data.skills.join(', ')}`);
      }
      
      // Refresh profile to show new resume
      fetchProfile();
      
    } catch (err) {
      console.error('Resume upload error:', err);
      notify('error', err.response?.data?.error || 'Failed to upload resume');
    }
  };

  const viewResume = async (filename) => {
    if (!filename) return;
    try {
      // Use proxy in package.json so relative path works in dev
      const res = await axios.get(`/api/uploads/${filename}`, { responseType: 'blob' });
      const blob = new Blob([res.data]);
      const url = window.URL.createObjectURL(blob);
      window.open(url, '_blank');
    } catch (err) {
      console.error('Error fetching resume', err);
      notify('error', 'Unable to fetch resume');
    }
  };

  const applyForJob = async (jobId) => {
    try {
      setApplyingJobId(jobId);
      await axios.post('http://localhost:5000/api/applications', {
        job_id: jobId,
        cover_letter: 'I am interested in this position.'
      });
      
      // Mark this job as applied
      setAppliedJobIds(prev => new Set([...prev, jobId]));
      
      notify('success', 'Application submitted successfully! Redirecting to your applications...');
      
      // Refresh applications list and switch to applications tab
      await fetchMyApplications();
      await fetchRecommendedJobs();
      
      // Switch to applications tab after a short delay
      setTimeout(() => {
        setActiveTab('applications');
      }, 500);
    } catch (error) {
      const errorMsg = error.response?.data?.error || 'Error applying for job';
      notify('error', errorMsg);
    } finally {
      setApplyingJobId(null);
    }
  };

  return (
    <Container className="mt-4">
      <Paper elevation={1} sx={{ p: 2, mb: 3 }}>
        <Box display="flex" alignItems="center" justifyContent="space-between">
          <div>
            <Typography variant="h5" component="div">Student Dashboard</Typography>
            <Typography variant="body2" color="text.secondary">Welcome back{profile.full_name ? `, ${profile.full_name}` : ''} — manage your profile and applications.</Typography>
          </div>
          <div>
            {profile.skills && (
              <div>
                {profile.skills.split(',').slice(0,5).map(s => (
                  <Chip key={s} label={s.trim()} size="small" sx={{ mr: 0.5 }} />
                ))}
              </div>
            )}
          </div>
        </Box>
      </Paper>
      
      <Tabs activeKey={activeTab} onSelect={setActiveTab} className="mb-3">
        <Tab eventKey="profile" title="My Profile">
          <Grid container spacing={3}>
            <Grid item xs={12} md={4}>
              <MuiCard>
                <MuiCardContent>
                  <Box display="flex" alignItems="center" mb={2}>
                    <Avatar sx={{ width: 64, height: 64, mr: 2 }}>{profile.full_name ? profile.full_name.charAt(0) : 'S'}</Avatar>
                    <div>
                      <Typography variant="h6">{profile.full_name || 'Your Name'}</Typography>
                      <Typography variant="body2" color="text.secondary">{profile.university || 'University / Course'}</Typography>
                    </div>
                  </Box>

                  <Divider sx={{ my: 1 }} />

                  <Typography variant="subtitle2" sx={{ mt: 1 }}>Skills</Typography>
                  <Stack direction="row" spacing={1} sx={{ flexWrap: 'wrap', mt: 1 }}>
                    {profile.skills ? profile.skills.split(',').map(s => <Chip key={s} label={s.trim()} size="small" sx={{ mb: 1 }} />) : <Typography variant="body2" color="text.secondary">No skills listed</Typography>}
                  </Stack>

                  <Typography variant="subtitle2" sx={{ mt: 2 }}>Resume</Typography>
                  <div>
                    {profile.resume_url ? (
                      <div>
                        <Typography variant="body2" sx={{ wordBreak: 'break-all' }}>{profile.resume_url}</Typography>
                        <Button variant="link" onClick={() => viewResume(profile.resume_url)}>View Resume</Button>
                      </div>
                    ) : (
                      <Typography variant="body2" color="text.secondary">No resume uploaded</Typography>
                    )}
                  </div>
                </MuiCardContent>
                <MuiCardActions>
                  <Button onClick={() => setActiveTab('jobs')} variant="outline-primary">See Recommended Jobs</Button>
                </MuiCardActions>
              </MuiCard>
            </Grid>

            <Grid item xs={12} md={8}>
              <MuiCard>
                <MuiCardContent>
                  <Typography variant="h6">Edit Profile</Typography>
                  <Box component="div" sx={{ mt: 2 }}>
                    <Form onSubmit={handleProfileUpdate}>
                      <Grid container spacing={2}>
                        <Grid item xs={12} md={6}>
                          <Form.Group className="mb-3">
                            <Form.Label>Full Name</Form.Label>
                            <Form.Control type="text" name="full_name" defaultValue={profile.full_name} required />
                          </Form.Group>
                        </Grid>
                        <Grid item xs={12} md={6}>
                          <Form.Group className="mb-3">
                            <Form.Label>Phone</Form.Label>
                            <Form.Control type="tel" name="phone" defaultValue={profile.phone} />
                          </Form.Group>
                        </Grid>

                        <Grid item xs={12} md={6}>
                          <Form.Group className="mb-3">
                            <Form.Label>University</Form.Label>
                            <Form.Control type="text" name="university" defaultValue={profile.university} />
                          </Form.Group>
                        </Grid>

                        <Grid item xs={12} md={6}>
                          <Form.Group className="mb-3">
                            <Form.Label>Course</Form.Label>
                            <Form.Control type="text" name="course" defaultValue={profile.course} />
                          </Form.Group>
                        </Grid>

                        <Grid item xs={12} md={4}>
                          <Form.Group className="mb-3">
                            <Form.Label>Year of Study</Form.Label>
                            <Form.Control type="text" name="year_of_study" defaultValue={profile.year_of_study} />
                          </Form.Group>
                        </Grid>

                        <Grid item xs={12} md={4}>
                          <Form.Group className="mb-3">
                            <Form.Label>CGPA</Form.Label>
                            <Form.Control type="number" step="0.01" name="cgpa" defaultValue={profile.cgpa} />
                          </Form.Group>
                        </Grid>

                        <Grid item xs={12} md={4}>
                          <Form.Group className="mb-3">
                            <Form.Label>Skills (comma separated)</Form.Label>
                            <Form.Control as="textarea" rows={2} name="skills" defaultValue={profile.skills} placeholder="Python, Java, React, SQL, ..." />
                          </Form.Group>
                        </Grid>

                        <Grid item xs={12}>
                          <Form.Group className="mb-3">
                            <Form.Label>Projects</Form.Label>
                            <Form.Control as="textarea" rows={3} name="projects" defaultValue={profile.projects} />
                          </Form.Group>
                        </Grid>

                        <Grid item xs={12}>
                          <Form.Group className="mb-3">
                            <Form.Label>Certifications</Form.Label>
                            <Form.Control as="textarea" rows={2} name="certifications" defaultValue={profile.certifications} />
                          </Form.Group>
                        </Grid>

                        <Grid item xs={12}>
                          <Form onSubmit={handleResumeUpload}>
                            <Form.Group className="mb-3">
                              <Form.Label>Upload Resume</Form.Label>
                              <Form.Control type="file" name="resume" accept=".pdf,.txt,.doc,.docx" required />
                            </Form.Group>
                            <div className="d-flex justify-content-end">
                              <Button variant="secondary" type="submit">Upload Resume</Button>
                            </div>
                          </Form>
                        </Grid>

                        <Grid item xs={12}>
                          <div className="d-flex justify-content-end">
                            <Button variant="primary" type="submit">Update Profile</Button>
                          </div>
                        </Grid>
                      </Grid>
                    </Form>
                  </Box>
                </MuiCardContent>
              </MuiCard>
            </Grid>
          </Grid>
        </Tab>
        
        <Tab eventKey="jobs" title="Recommended Jobs">
          <Row>
            {recommendedJobs.map(job => (
              <Col md={6} key={job.id} className="mb-3">
                <Card>
                  <Card.Body>
                    <Card.Title>{job.title}</Card.Title>
                    <Card.Subtitle className="mb-2 text-muted">
                      {job.company} • {job.location}
                    </Card.Subtitle>
                    
                    <div className="mb-2">
                      <strong>Match Score:</strong>
                      <ProgressBar 
                        now={job.match_score} 
                        label={`${Math.round(job.match_score)}%`} 
                        variant={job.match_score > 70 ? 'success' : job.match_score > 40 ? 'warning' : 'danger'}
                        className="mt-1"
                      />
                    </div>
                    
                    {job.matching_skills.length > 0 && (
                      <div className="mb-2">
                        <strong>Matching Skills:</strong>
                        <div>
                          {job.matching_skills.map(skill => (
                            <Badge bg="success" className="me-1" key={skill}>
                              {skill}
                            </Badge>
                          ))}
                        </div>
                      </div>
                    )}
                    
                    <Button 
                      variant={appliedJobIds.has(job.id) ? "success" : "primary"}
                      onClick={() => applyForJob(job.id)}
                      disabled={appliedJobIds.has(job.id) || applyingJobId === job.id}
                    >
                      {applyingJobId === job.id ? (
                        <>
                          <span className="spinner-border spinner-border-sm me-2" role="status" aria-hidden="true"></span>
                          Applying...
                        </>
                      ) : appliedJobIds.has(job.id) ? (
                        '✓ Applied'
                      ) : (
                        'Apply Now'
                      )}
                    </Button>
                  </Card.Body>
                </Card>
              </Col>
            ))}
          </Row>
        </Tab>
      </Tabs>
      <Tabs activeKey={activeTab} onSelect={setActiveTab} className="mb-3">
        <Tab eventKey="applications" title="My Applications">
          <Row>
            {myApplications.map(app => (
              <Col md={6} key={app.id} className="mb-3">
                <Card>
                  <Card.Body>
                    <Card.Title>{app.job_title}</Card.Title>
                    <Card.Subtitle className="mb-2 text-muted">{app.company}</Card.Subtitle>
                    <div>
                      <strong>Status:</strong> <Badge bg={
                        app.status === 'applied' ? 'warning' :
                        app.status === 'shortlisted' ? 'success' : 'secondary'
                      }>{app.status}</Badge>
                    </div>
                    <small className="text-muted">Applied on {new Date(app.applied_at).toLocaleDateString()}</small>
                  </Card.Body>
                </Card>
              </Col>
            ))}
          </Row>
        </Tab>
      </Tabs>
    </Container>
  );
};

export default StudentDashboard;