// C4 Security Middleware - Member: danfulani17 - Group 11 Topic 9
// Authentication & Authorization for NWU Alumni Connect

const jwt = require('jsonwebtoken');

// Verify JWT Token
function authenticateToken(req, res, next) {
  const token = req.headers['authorization'];
  if (!token) return res.status(401).json({ error: 'Access denied - No token' });
  
  jwt.verify(token, process.env.JWT_SECRET, (err, user) => {
    if (err) return res.status(403).json({ error: 'Invalid token' });
    req.user = user;
    next();
  });
}

// Role-based Authorization
function authorizeRole(roles) {
  return (req, res, next) => {
    if (!roles.includes(req.user.role)) {
      return res.status(403).json({ error: 'Forbidden - Insufficient role' });
    }
    next();
  };
}

// Verify NWU Alumni (Matric Number check)
function verifyAlumni(req, res, next) {
  const matricPattern = /^NWU\/\d{2}\/\d{4}$/;
  if (!matricPattern.test(req.body.matricNo)) {
    return res.status(400).json({ error: 'Invalid NWU Matric Number' });
  }
  next();
}

module.exports = { authenticateToken, authorizeRole, verifyAlumni };