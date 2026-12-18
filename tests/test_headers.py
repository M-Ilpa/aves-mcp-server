from server.security.headers_checker import check_headers

result = check_headers("https://www.theitorbit.com/")

print(result)