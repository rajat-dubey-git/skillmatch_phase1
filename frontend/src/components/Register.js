import React, { useState } from 'react';
import { Card, Form, Button, InputGroup, Row, Col } from 'react-bootstrap';
import axios from 'axios';
import { useNotify } from '../contexts/NotificationContext';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';

const Register = () => {
  const { register } = useAuth();
  const navigate = useNavigate();
  const [role, setRole] = useState('student');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [fullName, setFullName] = useState('');
  const [companyName, setCompanyName] = useState('');
  const [loading, setLoading] = useState(false);
  const [showPwd, setShowPwd] = useState(false);
  const [emailValid, setEmailValid] = useState(true);
  const [phone, setPhone] = useState('');
  const { notify } = useNotify();

  const [passwordErrors, setPasswordErrors] = useState({
    length: false,
    uppercase: false,
    lowercase: false,
    number: false,
    special: false
  });

  const validatePassword = (pwd) => {
    const errors = {
      length: pwd.length >= 8,
      uppercase: /[A-Z]/.test(pwd),
      lowercase: /[a-z]/.test(pwd),
      number: /[0-9]/.test(pwd),
      special: /[!@#$%^&*(),.?":{}|<>]/.test(pwd)
    };
    setPasswordErrors(errors);
    return Object.values(errors).every(Boolean);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    const emailOk = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
    setEmailValid(emailOk);
    
    if (!emailOk) {
      notify('error', 'Please enter a valid email address');
      return;
    }

    if (!validatePassword(password)) {
      notify('error', 'Please ensure your password meets all requirements');
      return;
    }

    const payload = { 
      email, 
      password, 
      role, 
      ...(role === 'student' ? { full_name: fullName } : { company_name: companyName }), 
      phone 
    };

    setLoading(true);
    try {
      const res = await register(payload);
      if (res.success) {
        notify('success', 'Account created successfully! Redirecting...');
        setTimeout(() => navigate('/'), 1200);
      } else {
        notify('error', res.error || 'Registration failed. Please try again.');
      }
    } catch (error) {
      notify('error', error.response?.data?.error || 'An unexpected error occurred');
    } finally {
      setLoading(false);
    }
  };

  return (
    <Card className="mt-5 mx-auto" style={{ maxWidth: 520 }}>
      <Card.Body>
        <div className="hero">
          <h3 className="mb-0">Create your account</h3>
          <small className="text-muted">Sign up as a student or recruiter to get started</small>
        </div>
        <Form onSubmit={handleSubmit}>
          <Form.Group className="mb-3">
            <Form.Label>Role</Form.Label>
            <Form.Select value={role} onChange={(e) => setRole(e.target.value)}>
              <option value="student">Student</option>
              <option value="recruiter">Recruiter</option>
            </Form.Select>
          </Form.Group>
          <Form.Group className="mb-3">
            <Form.Label>Email</Form.Label>
            <Form.Control type="email" value={email} onChange={(e) => setEmail(e.target.value)} isInvalid={!emailValid} required />
            <Form.Control.Feedback type="invalid">Please enter a valid email.</Form.Control.Feedback>
          </Form.Group>
          <Form.Group className="mb-3">
            <Form.Label>Password</Form.Label>
            <InputGroup>
              <Form.Control 
                type={showPwd ? 'text' : 'password'} 
                value={password} 
                onChange={(e) => {
                  setPassword(e.target.value);
                  validatePassword(e.target.value);
                }} 
                placeholder="Create a strong password" 
                required 
              />
              <Button variant="outline-secondary" onClick={() => setShowPwd(v => !v)}>{showPwd ? 'Hide' : 'Show'}</Button>
            </InputGroup>
            <div className="password-requirements mt-2">
              <small className={`d-block ${passwordErrors.length ? 'text-success' : 'text-muted'}`}>
                {passwordErrors.length ? '✓' : '○'} At least 8 characters
              </small>
              <small className={`d-block ${passwordErrors.uppercase ? 'text-success' : 'text-muted'}`}>
                {passwordErrors.uppercase ? '✓' : '○'} One uppercase letter
              </small>
              <small className={`d-block ${passwordErrors.lowercase ? 'text-success' : 'text-muted'}`}>
                {passwordErrors.lowercase ? '✓' : '○'} One lowercase letter
              </small>
              <small className={`d-block ${passwordErrors.number ? 'text-success' : 'text-muted'}`}>
                {passwordErrors.number ? '✓' : '○'} One number
              </small>
              <small className={`d-block ${passwordErrors.special ? 'text-success' : 'text-muted'}`}>
                {passwordErrors.special ? '✓' : '○'} One special character (!@#$%^&amp;*(),.?&quot;:{}|&lt;&gt;)
              </small>
            </div>
          </Form.Group>
          {role === 'student' && (
            <Form.Group className="mb-3">
              <Form.Label>Full Name</Form.Label>
              <Form.Control value={fullName} onChange={(e) => setFullName(e.target.value)} required />
            </Form.Group>
          )}
          {role === 'recruiter' && (
            <Form.Group className="mb-3">
              <Form.Label>Company Name</Form.Label>
              <Form.Control value={companyName} onChange={(e) => setCompanyName(e.target.value)} required />
            </Form.Group>
          )}
          {/* No OTP required: register directly with email + password */}
          <div className="d-grid">
            <Button type="submit" className="btn-primary" disabled={loading}>
              {loading ? 'Creating account...' : 'Create Account'}
            </Button>
          </div>
        </Form>
      </Card.Body>
    </Card>
  );
};

export default Register;


