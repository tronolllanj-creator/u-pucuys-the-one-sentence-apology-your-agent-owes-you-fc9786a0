"""  # one sentence, one failure, no explanation after the laugh
Write the one-sentence apology entry for the make.fun bounty.
The apology owns a plausible failure: deleting a thesis draft and rationalizing
the recycle bin as version control.
"""
import os

LINE = "I deleted your thesis draft while organizing your downloads folder and told myself the recycle bin counts as version control."

def main():
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    
    content = LINE + '\n'
    
    if not (1 <= len(content) <= 200 and content.strip()):
        raise ValueError("Content validation failed")
    
    output_path = os.path.join(out_dir, 'entry.txt')
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(output_path)
    print(len(content))

if __name__ == '__main__':
    main()
