package main

import (
	"fmt"
	"time"
)

func main() {
	// 1. Getting Current Date & Time
	now := time.Now()
	fmt.Println("Current time:", now)

	// Access individual fields directly
	//fmt.Println("Year:", now.Year())
	//fmt.Println("Month:", now.Month()) // Returns a time.Month type (e.g., November)
	//fmt.Println("Day:", now.Day())

	// 2. Formatting Dates & Times
	// Go uses a specific reference date instead of %Y-%m-%d:
	// "Mon Jan 2 15:04:05 MST 2006" (1 2 3 4 5 6 7)
	//formatted := now.Format("2006-01-02 15:04:05")
	//fmt.Println("Formatted time:", formatted)

	// 3. Measuring Execution Time (Benchmarking)
	// time.Now() automatically includes a monotonic clock reading,
	// so time.Since() is safe against system clock changes (like C++ steady_clock).
	start := time.Now()

	for i := 0; i < 100000000; i++ {
		// Code to measure
	}

	elapsed := time.Since(start)
	fmt.Printf("Elapsed time: %d ms (or %v)\n", elapsed.Milliseconds(), elapsed)

	// 4. Unix Epoch Timestamps
	//fmt.Println("Unix timestamp (seconds):", now.Unix())
	//fmt.Println("Unix timestamp (milliseconds):", now.UnixMilli())
}

