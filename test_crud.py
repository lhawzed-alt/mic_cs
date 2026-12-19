import httpx

# 测试创建
r = httpx.post('http://localhost:8000/v1/configs', json={
    'api_key': 'test-key-123',
    'base_url': 'https://api.test.com/v1',
    'models': ['test-model-a', 'test-model-b']
}, timeout=5)
print('POST /v1/configs:', r.status_code, r.json())

# 测试获取所有配置
r2 = httpx.get('http://localhost:8000/v1/configs', timeout=5)
print('\nGET /v1/configs after create:')
for c in r2.json()['configs']:
    print('  ID', c['id'], ':', c['base_url'], '-', c['models'])

# 测试更新 (找到新创建的id，应该是4)
new_id = str(max([int(c['id']) for c in r2.json()['configs']]))
r3 = httpx.put(f'http://localhost:8000/v1/configs/{new_id}', json={
    'api_key': 'updated-key',
    'base_url': 'https://api.updated.com/v1',
    'models': ['updated-model']
}, timeout=5)
print('\nPUT /v1/configs/' + new_id + ':', r3.status_code, r3.json())

# 测试重排序
r4 = httpx.post('http://localhost:8000/v1/configs/reorder', json={
    'ordered_ids': [new_id, '1', '2', '3']
}, timeout=5)
print('\nPOST /v1/configs/reorder:', r4.status_code, r4.json())

# 验证排序后
r5 = httpx.get('http://localhost:8000/v1/configs', timeout=5)
print('\nGET /v1/configs after reorder:')
for c in r5.json()['configs']:
    print('  ID', c['id'], ':', c['base_url'])

# 测试删除
r6 = httpx.delete(f'http://localhost:8000/v1/configs/{new_id}', timeout=5)
print('\nDELETE /v1/configs/' + new_id + ':', r6.status_code, r6.json())

r7 = httpx.get('http://localhost:8000/v1/configs', timeout=5)
print('\nGET /v1/configs after delete:')
for c in r7.json()['configs']:
    print('  ID', c['id'], ':', c['base_url'])