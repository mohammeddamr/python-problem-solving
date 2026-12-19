"""Interactive Bookmark Manager CLI | Day 04 | Videos 41–50.
Independent solution: see README.md. No finished solution included.
"""

# Commands to support: add, remove, check, list, quit.
# Use input() to read the command; ask for a URL on add/remove/check.
# TODO: Set up counters and a command-controlled while loop.
# TODO: Handle add, remove, check, list, quit, and unknown commands.
# TODO: Print final statistics after the loop terminates.


# ## Requirements

# 1. Repeatedly ask `Command: ` and normalize command input using `strip().lower()`.
# 2. Implement `add`, `remove`, `check`, `list`, and `quit` with `while` and `if/elif/else`.
# 3. For `add`, `remove`, or `check`, ask for a `URL: ` and remove surrounding spaces.
# 4. `add`: accept only a nonempty HTTPS URL with **at least one character after** `https://`; report `INVALID URL` otherwise. If already saved, say `ALREADY SAVED`; else append and say `ADDED`.
# 5. `remove`: remove an existing exact URL with `remove()` and print `REMOVED`; otherwise print `NOT FOUND`.
# 6. `check`: say `FOUND` when URL is an exact member, else `NOT FOUND`.
# 7. `list`: print an **alphabetically sorted copy** of the bookmarks, without reordering the stored list.
# 8. Any other command except `quit` should print `UNKNOWN COMMAND` without terminating.
# 9. On `quit`, print `GOODBYE` followed by final saved count and the number of **successful** additions and removals.
# 10. The loop must terminate on `quit` without using `for` or a custom function.

# ## Expected Output

# Input sequence (one line per prompt):

# ```text
# add
# https://fastapi.tiangolo.com
# add
# https://github.com
# add
# ftp://internal
# check
# https://docs.python.org
# remove
# https://github.com
# remove
# https://missing.dev
# list
# quit
# ```

# Expected response lines (input prompts omitted):

# ```text
# ADDED
# ALREADY SAVED
# INVALID URL
# FOUND
# REMOVED
# NOT FOUND
# ['https://docs.python.org', 'https://fastapi.tiangolo.com']
# GOODBYE
# Saved: 2
# Successful Adds: 1
# Successful Removes: 1
# ```


bookmarks = ["https://docs.python.org", "https://github.com"]

#solution:

command=input("command:").strip().lower()
add,rem=0,0
while command!="quit":
    
    if command=="add":
        url=input("URL:").strip().lower()
        if url.startswith("https://") and len(url)>8:
            if url in bookmarks:
                print("aleady included")
            else:
                bookmarks.append(url)
                add+=1
                print("ADDED")
        else:
            print("invalid url")
    elif command=="remove":
        url=input("URL:").strip().lower()
        if url not in bookmarks:
            print("not found")
        else:
         bookmarks.remove(url)
         rem+=1
         print("REMOVED")
    elif  command=="check":
        url=input("URL:").strip().lower()
        if url in bookmarks:
            print("found")
        else:
            print("not found")
    elif command=="list":
        print(sorted(bookmarks))
    else:
        print("UNKNOWN COMMAND")
    command=input("command:").strip().lower()

print(f"""GOODBYE
        Saved:{len(bookmarks)}
        Successful Adds:{add}
        Successful Removes: {rem} 
        """)


# 1. Repeatedly ask `Command: ` and normalize command input using `strip().lower()`.
# 2. Implement `add`, `remove`, `check`, `list`, and `quit` with `while` and `if/elif/else`.
# 3. For `add`, `remove`, or `check`, ask for a `URL: ` and remove surrounding spaces.
# 4. `add`: accept only a nonempty HTTPS URL with **at least one character after** `https://`; report `INVALID URL` otherwise. If already saved, say `ALREADY SAVED`; else append and say `ADDED`.
# 5. `remove`: remove an existing exact URL with `remove()` and print `REMOVED`; otherwise print `NOT FOUND`.
# 6. `check`: say `FOUND` when URL is an exact member, else `NOT FOUND`.
# 7. `list`: print an **alphabetically sorted copy** of the bookmarks, without reordering the stored list.
# 8. Any other command except `quit` should print `UNKNOWN COMMAND` without terminating.
# 9. On `quit`, print `GOODBYE` followed by final saved count and the number of **successful** additions and removals.
# 10. The loop must terminate on `quit` without using `for` or a custom function.
