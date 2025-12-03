import React, { useState } from 'react';
import { Card, Form, Button, InputGroup } from 'react-bootstrap';
import axios from 'axios';
import { useNotify } from '../contexts/NotificationContext';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';

const Login = () => {
  const { login } = useAuth();
  const navigate = useNavigate();
  const { notify } = useNotify();
  // only email/password login - OTP removed
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [showPwd, setShowPwd] = useState(false);
  const [emailValid, setEmailValid] = useState(true);

  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    const emailOk = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
    setEmailValid(emailOk);
    if (!emailOk) {
      notify('error', 'Please enter a valid email address');
      return;
    }

    setLoading(true);
    try {
      const res = await login(email, password);
      if (res.success) {
        notify('success', 'Logged in successfully');
        navigate('/');
      } else {
        notify('error', res.error || 'Login failed');
      }
    } catch (err) {
      notify('error', err.response?.data?.error || 'Login failed');
    } finally {
      setLoading(false);
    }
  };

  // removed OTP-related functions

  return (
    <Card className="mt-5 mx-auto" style={{ maxWidth: 480 }}>
      <Card.Body>
        <div className="hero">
          <h3 className="mb-0">Welcome back</h3>
          <small className="text-muted">Sign in to access your dashboard</small>
        </div>
        <Form onSubmit={handleSubmit} className="mb-3">
          <Form.Group className="mb-3">
            <Form.Label>Email</Form.Label>
            <Form.Control type="email" value={email} onChange={(e) => setEmail(e.target.value)} isInvalid={!emailValid} required />
            <Form.Control.Feedback type="invalid">Please enter a valid email.</Form.Control.Feedback>
          </Form.Group>
          <Form.Group className="mb-3">
            <Form.Label>Password</Form.Label>
            <InputGroup>
              <Form.Control type={showPwd ? 'text' : 'password'} value={password} onChange={(e) => setPassword(e.target.value)} required />
              <Button variant="outline-secondary" onClick={() => setShowPwd(v => !v)}>{showPwd ? 'Hide' : 'Show'}</Button>
            </InputGroup>
          </Form.Group>
          <div className="d-grid">
            <Button type="submit" className="btn-primary">Login</Button>
          </div>
        </Form>
      </Card.Body>
    </Card>
  );
};

export default Login;
