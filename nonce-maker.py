#import the secrets dependency
#before using it, type to STDIN: pip install secrets
import secrets

#make and assign our nonce
nonce = secrets.token_urlsafe(16)

#print to console of Python
print(nonce)

#usage: 
# <script nonce="gHfdQW43XS-WfdsD">...</script>
# <link nonce="sfde4dRFSER-d4s3" />
# <button onclick="..." nonce="es3SsR3sfds33sA">...</button>
