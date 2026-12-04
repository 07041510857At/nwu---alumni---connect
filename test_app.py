import app as myapp
client = myapp.app.test_client()
def test_register():
    r = client.post('/api/register', json={'name':'Test User','email':'test123@nwu.edu.ng','password':'Test12345','grad_year':'2024','course':'CSC'})
    assert r.status_code in [201,400]
    print('Register test passed')
def test_jobs():
    r = client.get('/api/jobs')
    assert r.status_code == 200
    print('Jobs test passed')
def test_alumni():
    r = client.get('/api/alumni')
    assert r.status_code == 200
    print('Alumni test passed')
if __name__=='__main__':
    test_register(); test_jobs(); test_alumni(); print('All tests passed')
