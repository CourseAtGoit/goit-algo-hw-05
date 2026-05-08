import timeit
from boyer_moore import boyer_moore_search
from kmp_alg import kmp_search
from rabin_karp import rabin_karp_search

def read_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()

def format_table(headers, rows):
    """Format and print table"""
    # Calculate column widths
    col_widths = [len(h) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            col_widths[i] = max(col_widths[i], len(str(cell)))
    
    # Print header
    header_row = " | ".join(h.ljust(col_widths[i]) for i, h in enumerate(headers))
    print(header_row)
    print("-" * len(header_row))
    
    # Print rows
    for row in rows:
        print(" | ".join(str(cell).ljust(col_widths[i]) for i, cell in enumerate(row)))
    print()

def main():
    # Test data
    test_configs = [
        {
            'file': 'text1.txt',
            'real_pattern': 'алгоритм',
            'fake_pattern': 'xyzzyx12345'
        },
        {
            'file': 'text2.txt',
            'real_pattern': 'база даних',
            'fake_pattern': 'xyzzyx12345'
        }
    ]
    
    all_results = []
    file_results = {}
    
    for config in test_configs:
        text = read_file(config['file'])
        real_pattern = config['real_pattern']
        fake_pattern = config['fake_pattern']
        
        print(f"\n{'='*80}")
        print(f"Testing file: {config['file']}")
        print(f"Text length: {len(text)} characters")
        print(f"Real pattern: '{real_pattern}'")
        print(f"Fake pattern: '{fake_pattern}'")
        print(f"{'='*80}\n")
        
        # Test with real pattern
        print("RESULTS FOR REAL PATTERN:")
        kmp_time = timeit.timeit(lambda: kmp_search(text, real_pattern), number=1000)
        boyer_moore_time = timeit.timeit(lambda: boyer_moore_search(text, real_pattern), number=1000)
        rabin_karp_time = timeit.timeit(lambda: rabin_karp_search(text, real_pattern), number=1000)
        
        real_results = [
            ['KMP', f'{kmp_time:.6f}', '✓'],
            ['Boyer-Moore', f'{boyer_moore_time:.6f}', '✓'],
            ['Rabin-Karp', f'{rabin_karp_time:.6f}', '✓']
        ]
        
        format_table(['Algorithm', 'Time (seconds)', 'Found'], real_results)
        
        # Test with fake pattern
        print("RESULTS FOR FAKE PATTERN:")
        kmp_time_fake = timeit.timeit(lambda: kmp_search(text, fake_pattern), number=1000)
        boyer_moore_time_fake = timeit.timeit(lambda: boyer_moore_search(text, fake_pattern), number=1000)
        rabin_karp_time_fake = timeit.timeit(lambda: rabin_karp_search(text, fake_pattern), number=1000)
        
        fake_results = [
            ['KMP', f'{kmp_time_fake:.6f}', '✗'],
            ['Boyer-Moore', f'{boyer_moore_time_fake:.6f}', '✗'],
            ['Rabin-Karp', f'{rabin_karp_time_fake:.6f}', '✗']
        ]
        
        format_table(['Algorithm', 'Time (seconds)', 'Found'], fake_results)
        
        # Store results for analysis
        file_key = config['file'].replace('.txt', '')
        file_results[file_key] = {
            'real': {
                'kmp': kmp_time,
                'boyer_moore': boyer_moore_time,
                'rabin_karp': rabin_karp_time
            },
            'fake': {
                'kmp': kmp_time_fake,
                'boyer_moore': boyer_moore_time_fake,
                'rabin_karp': rabin_karp_time_fake
            }
        }
        
        # Find fastest algorithm for this file
        real_times = {'KMP': kmp_time, 'Boyer-Moore': boyer_moore_time, 'Rabin-Karp': rabin_karp_time}
        fake_times = {'KMP': kmp_time_fake, 'Boyer-Moore': boyer_moore_time_fake, 'Rabin-Karp': rabin_karp_time_fake}
        
        fastest_real = min(real_times, key=lambda x: real_times[x])
        fastest_fake = min(fake_times, key=lambda x: fake_times[x])
        
        print(f"Fastest for real pattern: {fastest_real} ({real_times[fastest_real]:.6f}s)")
        print(f"Fastest for fake pattern: {fastest_fake} ({fake_times[fastest_fake]:.6f}s)")
        print()
    
    # Generate summary report
    print(f"\n{'='*80}")
    print("OVERALL COMPARISON SUMMARY")
    print(f"{'='*80}\n")
    
    # Calculate overall averages
    overall_times = {
        'KMP': 0,
        'Boyer-Moore': 0,
        'Rabin-Karp': 0
    }
    
    for file_key in file_results:
        overall_times['KMP'] += file_results[file_key]['real']['kmp'] + file_results[file_key]['fake']['kmp']
        overall_times['Boyer-Moore'] += file_results[file_key]['real']['boyer_moore'] + file_results[file_key]['fake']['boyer_moore']
        overall_times['Rabin-Karp'] += file_results[file_key]['real']['rabin_karp'] + file_results[file_key]['fake']['rabin_karp']
    
    summary_rows = [
        ['KMP', f'{overall_times["KMP"]:.6f}'],
        ['Boyer-Moore', f'{overall_times["Boyer-Moore"]:.6f}'],
        ['Rabin-Karp', f'{overall_times["Rabin-Karp"]:.6f}']
    ]
    
    format_table(['Algorithm', 'Total Time (seconds)'], summary_rows)
    
    fastest_overall = min(overall_times, key=lambda x: overall_times[x])
    print(f"✓ FASTEST ALGORITHM OVERALL: {fastest_overall}")
    print()

if __name__ == "__main__":
    main()