import urllib.request

url = 'http://127.0.0.1:5000/opd/8/download'
with urllib.request.urlopen(url) as resp:
	status = resp.status
	content_type = resp.getheader('Content-Type')
	content_length = resp.getheader('Content-Length')
	data = resp.read()

	print('Status:', status)
	print('Content-Type:', content_type)
	print('Content-Length:', content_length)

	with open('downloaded_test_opd.pdf', 'wb') as f:
		f.write(data)
	print('Wrote downloaded_test_opd.pdf')
