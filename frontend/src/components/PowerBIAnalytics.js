import React from 'react';
import { Container, Card, Row, Col } from 'react-bootstrap';

const PowerBIAnalytics = () => {
  return (
    <Container className="mt-4">
      <h2>SkillMatch Analytics Dashboard</h2>
      
      <Row className="mb-4">
        <Col md={12}>
          <Card>
            <Card.Header>
              <h5>Live Power BI Dashboard</h5>
            </Card.Header>
            <Card.Body>
              {process.env.REACT_APP_POWERBI_EMBED_URL ? (
                <div>
                  <iframe
                    title="Power BI"
                    width="100%"
                    height="600"
                    src={process.env.REACT_APP_POWERBI_EMBED_URL}
                    style={{ border: 0 }}
                    allowFullScreen
                  />
                </div>
              ) : (
                <div className="text-center p-5 border rounded bg-light">
                  <h4>📊 Power BI Analytics Integration</h4>
                  <p className="text-muted mb-4">
                    Real-time analytics dashboard showing platform metrics and skill trends
                  </p>
                  <Row>
                    <Col md={4}>
                      <div className="p-3">
                        <h6>📈 Skill Demand Trends</h6>
                        <small className="text-muted">Most in-demand skills by industry</small>
                      </div>
                    </Col>
                    <Col md={4}>
                      <div className="p-3">
                        <h6>🎯 Application Analytics</h6>
                        <small className="text-muted">Success rates and conversion metrics</small>
                      </div>
                    </Col>
                    <Col md={4}>
                      <div className="p-3">
                        <h6>👥 User Growth</h6>
                        <small className="text-muted">Platform adoption and engagement</small>
                      </div>
                    </Col>
                  </Row>
                  <div className="mt-4">
                    <p>
                      <strong>Integration Steps:</strong>
                    </p>
                    <ol className="text-start">
                      <li>Connect Power BI to your database</li>
                      <li>Create reports with skill trends, user metrics</li>
                      <li>Embed Power BI report using iframe or Power BI JavaScript API</li>
                      <li>Configure automatic data refresh</li>
                    </ol>
                  </div>
                </div>
              )}
            </Card.Body>
          </Card>
        </Col>
      </Row>
    </Container>
  );
};

export default PowerBIAnalytics;