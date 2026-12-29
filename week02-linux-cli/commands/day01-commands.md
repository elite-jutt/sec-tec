paru -s color
# Basic Linux Commands

| Command | Purpose |
| :--- | :--- |
| `pwd` | Current folder ka path dekhne ke liye |
| `ls` | Folder ke andar maujood files dekhne ke liye |
| `ls -la` | Hidden files samet saari files ki detail dekhne ke liye |
| `cd <folder>` | Kisi folder ke andar jaane ke liye |
| `cd ..` | Ek step peeche wale folder mein aane ke liye |
| `cd ~` | Seedha Home folder mein jaane ke liye |
| `mkdir <name>` | Naya folder banane ke liye |
| `touch <file>` | Nayi khali file banane ke liye |
| `cp <source> <dest>` | File copy karne ke liye |
| `cp -r <dir1> <dir2>` | Poora folder copy karne ke liye |
| `mv <old> <new>` | File/folder move karne ya naam badalne ke liye |
| `rm <file>` | File delete karne ke liye |
| `rm -rf <folder>` | Poora folder delete karne ke liye |
| `cat <file>` | File ke andar ka text parhne ke liye |
| `nano <file>` | Terminal mein file ko edit karne ke liye |
| `grep "<word>" <file>` | File mein se koi khaas lafz dhoondhne ke liye |
| `sudo <command>` | Command ko Admin (root) power se chalane ke liye |
| `clear` | Terminal screen saaf karne ke liye |
| `history` | Purani chalayi gayi commands dekhne ke liye |
| `man <command>` | Kisi command ki detail guide parhne ke liye |
| `exit` | Terminal band karne ke liye |



**practical
1. mkdir practice (Folder banaya)
2. cd practice (Andar gaye)
3. touch test.txt (File banayi)
4. nano test.txt (Kuch likh kar Ctrl+O, Enter, Ctrl+X se save kiya)
5. cat test.txt (Jo likha tha woh parha)
6. cd .. (Bahar aaye)
7. rm -rf practice (Practice folder delete kar diya)

# Week 2 Day 2 — Permissions & Redirection

- `ls -l`: File permissions (`rwx`), owner, aur group dikhata hai
- `chmod`: File ya folder ki permissions badalta hai
- `>` : File ko naye output se overwrite karta hai
- `>>`: File ke aakhir mein naya output add karta hai
- `2>` : Sirf error output (`stderr`) ko file mein bhejta hai
- `tee -a`: Output screen par bhi dikhata hai aur file ke aakhir mein save bhi karta hai
EOF

