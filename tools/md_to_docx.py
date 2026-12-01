import os
import sys

try:
    import pypandoc
except Exception as e:
    print('pypandoc not installed. Install with: pip install pypandoc')
    sys.exit(1)

INPUT = os.path.join(os.path.dirname(__file__), '..', 'AutoTrust_Research_Paper.md')
OUTPUT = os.path.join(os.path.dirname(__file__), '..', 'AutoTrust_Research_Paper.docx')

if not os.path.exists(INPUT):
    print('Input file not found:', INPUT)
    sys.exit(1)

print('Converting', INPUT, '->', OUTPUT)

extra_args = ['-M', 'title=AutoTrust Research Paper']

try:
    pypandoc.convert_file(INPUT, 'docx', outputfile=OUTPUT, extra_args=extra_args)
    print('Conversion complete. Output:', OUTPUT)
except Exception as e:
    print('Conversion failed:', e)
    sys.exit(1)
