import React, { useState, useEffect } from 'react';
import { Container, Row, Col, Card, Table, Tab, Tabs, Badge, Button } from 'react-bootstrap';
import axios from 'axios';

// Charts
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend,
  ArcElement,
} from 'chart.js';
import { Bar, Pie } from 'react-chartjs-2';

ChartJS.register(
  CategoryScale,
  LinearScale,
  BarElement,
  Title,
  Tooltip,
  Legend,
  ArcElement
);

const AdminDashboard = () => {
  const [stats, setStats] = useState({});
  const [users, setUsers] = useState([]);
  const [allJobs, setAllJobs] = useState([]);
  const [allApplications, setAllApplications] = useState([]);

  useEffect(() => {
    fetchStats();
    fetchAllUsers();
    fetchAllJobs();
    fetchAllApplications();
  }, []);

  // Derived data for charts
  const roleChartData = {
    labels: ['Students', 'Recruiters', 'Admins'],
    datasets: [
      {
        label: 'Users by Role',
        data: [stats.role_counts?.student || 0, stats.role_counts?.recruiter || 0, stats.role_counts?.admin || 0],
        backgroundColor: ['#0d6efd', '#198754', '#dc3545'],
      },
    ],
  };

  const userActivePie = {
    labels: ['Active', 'Inactive'],
    datasets: [
      {
        data: [users.filter(u => u.is_active).length, users.filter(u => !u.is_active).length],
        backgroundColor: ['#0d6efd', '#6c757d'],
      },
    ],
  };

  const fetchStats = async () => {
    try {
      const response = await axios.get('http://localhost:5000/api/admin/stats');
      setStats(response.data);
    } catch (error) {
      console.error('Error fetching stats:', error);
    }
  };

  const fetchAllUsers = async () => {
    try {
      const response = await axios.get('http://localhost:5000/api/admin/users');
      setUsers(response.data);
    } catch (error) {
      console.error('Error fetching users:', error);
    }
  };

  const fetchAllJobs = async () => {
    try {
      const response = await axios.get('http://localhost:5000/api/admin/jobs');
      setAllJobs(response.data);
    } catch (error) {
      console.error('Error fetching jobs:', error);
    }
  };

  const fetchAllApplications = async () => {
    try {
      const response = await axios.get('http://localhost:5000/api/admin/applications');
      setAllApplications(response.data);
    } catch (error) {
      console.error('Error fetching applications:', error);
    }
  };

  const toggleUserStatus = async (userId, currentStatus) => {
    try {
      await axios.put(`http://localhost:5000/api/admin/users/${userId}`, {
        is_active: !currentStatus
      });
      fetchAllUsers();
      alert('User status updated!');
    } catch (error) {
      alert('Error updating user status');
    }
  };

  return (
    <Container className="mt-4">
      <h2>Admin Dashboard</h2>
      
      {/* Statistics Cards */}
      <Row className="mb-4">
        <Col md={3}>
          <Card className="text-center bg-primary text-white">
            <Card.Body>
              <Card.Title>Total Students</Card.Title>
              <h2>{stats.total_students || 0}</h2>
            </Card.Body>
          </Card>
        </Col>
        <Col md={3}>
          <Card className="text-center bg-success text-white">
            <Card.Body>
              <Card.Title>Total Recruiters</Card.Title>
              <h2>{stats.total_recruiters || 0}</h2>
            </Card.Body>
          </Card>
        </Col>
        <Col md={3}>
          <Card className="text-center bg-danger text-white">
            <Card.Body>
              <Card.Title>Total Admins</Card.Title>
              <h2>{stats.total_admins || 0}</h2>
            </Card.Body>
          </Card>
        </Col>
        <Col md={3}>
          <Card className="text-center bg-warning text-white">
            <Card.Body>
              <Card.Title>Total Jobs</Card.Title>
              <h2>{stats.total_jobs || 0}</h2>
            </Card.Body>
          </Card>
        </Col>
        <Col md={3} className="mt-3">
          <Card className="text-center bg-info text-white">
            <Card.Body>
              <Card.Title>Total Applications</Card.Title>
              <h2>{stats.total_applications || 0}</h2>
            </Card.Body>
          </Card>
        </Col>
      </Row>

      <Tabs defaultActiveKey="analytics" className="mb-3">
        <Tab eventKey="analytics" title="Platform Analytics">
          <Row>
            <Col md={6}>
              <Card>
                <Card.Header>
                  <h5>Power BI Analytics Dashboard</h5>
                </Card.Header>
                <Card.Body>
                  <div className="text-center p-4 border rounded">
                    <h6>Power BI Dashboard Integration</h6>
                    <p className="text-muted">
                      Connect your Power BI dashboard to visualize:
                    </p>
                    <ul className="text-start">
                      <li>Skill demand trends</li>
                      <li>Application success rates</li>
                      <li>User growth analytics</li>
                      <li>Geographic distribution</li>
                      <li>Top skills by industry</li>
                    </ul>
                    <Button 
                      variant="primary"
                      onClick={() => {
                        // Open Microsoft Power BI Service
                        window.open('https://app.powerbi.com', '_blank');
                      }}
                    >
                      Open Power BI Dashboard
                    </Button>
                  </div>
                </Card.Body>
              </Card>
            </Col>
            
            <Col md={6}>
              <Card className="mb-3">
                <Card.Header>
                  <h5>Users by Role</h5>
                </Card.Header>
                <Card.Body>
                  <Bar data={roleChartData} options={{ responsive: true, plugins: { legend: { display: false } } }} />
                </Card.Body>
              </Card>

              <Card>
                <Card.Header>
                  <h5>User Activity</h5>
                </Card.Header>
                <Card.Body>
                  <Pie data={userActivePie} options={{ responsive: true, plugins: { legend: { position: 'bottom' } } }} />
                  <div className="mt-3">
                    <Table striped bordered>
                      <tbody>
                        <tr>
                          <td><strong>Active Students</strong></td>
                          <td>{users.filter(u => u.role === 'student' && u.is_active).length}</td>
                        </tr>
                        <tr>
                          <td><strong>Active Recruiters</strong></td>
                          <td>{users.filter(u => u.role === 'recruiter' && u.is_active).length}</td>
                        </tr>
                        <tr>
                          <td><strong>Active Jobs</strong></td>
                          <td>{allJobs.filter(j => j.is_active).length}</td>
                        </tr>
                        <tr>
                          <td><strong>Application Rate</strong></td>
                          <td>
                            {stats.total_jobs ? 
                              ((stats.total_applications / stats.total_jobs) * 100).toFixed(1) : 0}%
                          </td>
                        </tr>
                      </tbody>
                    </Table>
                  </div>
                </Card.Body>
              </Card>
            </Col>
          </Row>
        </Tab>

        <Tab eventKey="users" title="User Management">
          <Card>
            <Card.Header>
              <h5>All Users</h5>
            </Card.Header>
            <Card.Body>
              <Table striped bordered hover responsive>
                <thead>
                  <tr>
                    <th>ID</th>
                    <th>Email</th>
                    <th>Role</th>
                    <th>Status</th>
                    <th>Created At</th>
                    <th>Actions</th>
                  </tr>
                </thead>
                <tbody>
                  {users.map(user => (
                    <tr key={user.id}>
                      <td>{user.id}</td>
                      <td>{user.email}</td>
                      <td>
                        <Badge bg={
                          user.role === 'admin' ? 'danger' :
                          user.role === 'recruiter' ? 'warning' : 'primary'
                        }>
                          {user.role}
                        </Badge>
                      </td>
                      <td>
                        <Badge bg={user.is_active ? 'success' : 'secondary'}>
                          {user.is_active ? 'Active' : 'Inactive'}
                        </Badge>
                      </td>
                      <td>{new Date(user.created_at).toLocaleDateString()}</td>
                      <td>
                        <Button
                          size="sm"
                          variant={user.is_active ? 'outline-danger' : 'outline-success'}
                          onClick={() => toggleUserStatus(user.id, user.is_active)}
                        >
                          {user.is_active ? 'Deactivate' : 'Activate'}
                        </Button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </Table>
            </Card.Body>
          </Card>
        </Tab>

        <Tab eventKey="jobs" title="Job Management">
          <Card>
            <Card.Header>
              <h5>All Job Postings</h5>
            </Card.Header>
            <Card.Body>
              <Table striped bordered hover responsive>
                <thead>
                  <tr>
                    <th>ID</th>
                    <th>Title</th>
                    <th>Company</th>
                    <th>Type</th>
                    <th>Applications</th>
                    <th>Status</th>
                    <th>Posted Date</th>
                  </tr>
                </thead>
                <tbody>
                  {allJobs.map(job => (
                    <tr key={job.id}>
                      <td>{job.id}</td>
                      <td>{job.title}</td>
                      <td>{job.company_name}</td>
                      <td>{job.job_type}</td>
                      <td>
                        <Badge bg="info">
                          {allApplications.filter(app => app.job_id === job.id).length}
                        </Badge>
                      </td>
                      <td>
                        <Badge bg={job.is_active ? 'success' : 'secondary'}>
                          {job.is_active ? 'Active' : 'Inactive'}
                        </Badge>
                      </td>
                      <td>{new Date(job.created_at).toLocaleDateString()}</td>
                    </tr>
                  ))}
                </tbody>
              </Table>
            </Card.Body>
          </Card>
        </Tab>
      </Tabs>
    </Container>
  );
};

export default AdminDashboard;