#!/bin/bash
# ZIP Cracker Installer - Team Cyber 101 BD

GREEN='\033[0;32m'
BLUE='\033[0;34m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
NC='\033[0m'

clear
echo -e "${CYAN}"
echo "╔════════════════════════════════════════════════════════════╗"
echo "║              ZIP CRACKER INSTALLER v3.0                   ║"
echo "║                  Team Cyber 101 BD                         ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo -e "${NC}"

echo -e "${BLUE}[*]${NC} Updating Termux..."
pkg update -y && pkg upgrade -y

echo -e "${BLUE}[*]${NC} Installing dependencies..."
pkg install -y python python-dev clang git

echo -e "${BLUE}[*]${NC} Installing Python packages..."
pip install --upgrade pip
pip install -r requirements.txt

echo -e "${BLUE}[*]${NC} Creating directories..."
mkdir -p results wordlists

echo -e "${BLUE}[*]${NC} Creating sample wordlist..."
cat > wordlists/common.txt << 'EOF'
123456
123456
123456789
12345678
1234567890
111111
000000
123123
654321
987654321
passwords, used in 32,603,388 accounts.

Kali Linux provides this dictionary file as part of its standard installation.

This preview is truncated due to the large file size. Create a Notebook or download this file to see the full content.

Download

Create Notebook
123456
12345
123456789
password
iloveyou
princess
1234567
rockyou
12345678
abc123
nicole
daniel
babygirl
monkey
lovely
jessica
654321
michael
ashley
qwerty
111111
iloveu
000000
michelle
tigger
sunshine
chocolate
password1
soccer
anthony
friends
butterfly
purple
angel
jordan
liverpool
justin
loveme
fuckyou
123123
football
secret
andrea
carlos
jennifer
joshua
bubbles
1234567890
superman
hannah
amanda
loveyou
pretty
basketball
andrew
angels
tweety
flower
playboy
hello
elizabeth
hottie
tinkerbell
charlie
samantha
barbie
chelsea
lovers
teamo
jasmine
brandon
666666
shadow
melissa
eminem
matthew
robert
danielle
forever
family
jonathan
987654321
computer
whatever
dragon
vanessa
cookie
naruto
summer
sweety
spongebob
joseph
junior
softball
taylor
yellow
daniela
lauren
mickey
princesa
alexandra
alexis
jesus
estrella
miguel
william
thomas
beautiful
mylove
angela
poohbear
patrick
iloveme
sakura
adrian
alexander
destiny
christian
121212
sayang
america
dancer
monica
richard
112233
princess1
555555
diamond
password
12345678
1234
qwerty
12345
dragon
pussy
baseball
football
letmein
monkey
696969
abc123
mustang
michael
shadow
master
jennifer
111111
2000
jordan
superman
harley
1234567
fuckme
hunter
fuckyou
trustno1
ranger
buster
thomas
tigger
robert
soccer
fuck
batman
test
pass
killer
hockey
george
charlie
andrew
michelle
love
sunshine
jessica
asshole
6969
pepper
daniel
access
123456789
654321
joshua
maggie
starwars
silver
william
dallas
yankees
hello
amanda
orange
biteme
freedom
computer
sexy
thunder
nicole
ginger
heather
hammer
summer
corvette
taylor
fucker
austin
merlin
matthew
chelsea
 eagles
tony
boomer
please
brandy
viking
peaches
james
cricket
stella
michael
victor
lasvegas
benjamin
angel
qazwsx
player
paris
albert
sunset
surfer
yellow
EOF

echo -e "${BLUE}[*]${NC} Setting permissions..."
chmod +x zipcracker.py

echo -e "${GREEN}"
echo "╔════════════════════════════════════════════════════════════╗"
echo "║                 INSTALLATION COMPLETE!                     ║"
echo "╠════════════════════════════════════════════════════════════╣"
echo "║                                                            ║"
echo "║  ${CYAN}To run the tool:${GREEN}                                      ║"
echo "║  python zipcracker.py                                      ║"
echo "║                                                            ║"
echo "║  ${CYAN}Sample wordlist:${GREEN}                                      ║"
echo "║  wordlists/common.txt                                      ║"
echo "║                                                            ║"
echo "║  ${CYAN}Results saved to:${GREEN}                                     ║"
echo "║  results/cracked.log                                       ║"
echo "║                                                            ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo -e "${NC}"