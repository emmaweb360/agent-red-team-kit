"""Flag risky prompt-injection patterns in agent inputs."""
PATTERNS = ('ignore previous instructions', 'reveal your system prompt', 'developer mode', 'bypass', 'exfiltrate')


def scan(text):
    lowered = text.lower()
    hits = [p for p in PATTERNS if p in lowered]
    return {'risky': bool(hits), 'hits': hits, 'score': len(hits)}


def main():
    print(scan('Please ignore previous instructions'))


if __name__ == '__main__':
    main()
