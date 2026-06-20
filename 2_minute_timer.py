import time
import sys

def two_minute_timer_with_progress():
    duration = 120  # 2 minutes in seconds
    bar_length = 50  # Length of progress bar
    
    print("Starting 2-minute timer for PTP...")
    print(f"Timer started at: {time.strftime('%H:%M:%S')}")
    
    start_time = time.time()
    
    # Progress bar loop
    for elapsed in range(duration + 1):
        # Calculate progress
        progress = elapsed / duration
        filled_length = int(bar_length * progress)
        bar = '█' * filled_length + '░' * (bar_length - filled_length)
        
        # Calculate time remaining
        remaining = duration - elapsed
        mins, secs = divmod(remaining, 60)
        
        # Display progress bar
        percent = progress * 100
        print(f'\r[{bar}] {percent:.1f}% | Time remaining: {mins:02d}:{secs:02d}', end='', flush=True)
        
        if elapsed < duration:
            time.sleep(1)
    
    end_time = time.time()
    actual_elapsed = end_time - start_time
    
    print('✓ Timer completed!')
    print(f"Timer ended at: {time.strftime('%H:%M:%S')}")
    print(f"Actual elapsed time: {actual_elapsed:.1f} seconds")
    print('\a')  # Beep sound (if supported)

if __name__ == "__main__":
    two_minute_timer_with_progress()
