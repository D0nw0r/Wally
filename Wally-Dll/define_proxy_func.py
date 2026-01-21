from string import Template

exported_func_name = input("[*] Enter the name of the target exported function: ")
with open('Dllmain-template', 'r') as f:
    content = f.read()


t = Template(content)
result = t.substitute(FuncName=exported_func_name)

# Write the modified content to a new file
with open(f"Dllmain.c", 'w') as file:
    file.write(result)

print(f"[*] DLL template created with exported function: {exported_func_name}")
print(f"[!] If using TestApp do not forget to update it with: {exported_func_name}")
