# Wally - Loading in a Flash!

![Alt text](./Wally.png)



## Wally is a shellcode stager/loader with built-in evasion capabilities

### Features:

- IoT Cammouflage
- Anti-Sandbox
- Dynamic Function Resolution
- API hashing
- Delayed Execution
- APC Injection
- Custom Staging configuration
- Indirect Syscalls via HellsHall
- DLL Unhooking 
- CRT Independant


The project can be compiled as an executable or dll (later described).


### To be implemented:

- Further anti-debugging / sandbox
- Conditional Unhooking
- Stageless configuration alernative
- Modular injection techniques

## How to use:

### Configuration

Wally is mainly used as a stager to fetch shellcode from a remote source. To obtain the source configuration a python script is included in the Wally-CodeBase directory.


Before compiling the project, Wally needs to be embeded with a configuration that specifies where to fetch the payload from.
```
py.exe .\gen_config.py
```

This python script will generate a ``config.json`` file which acts as a database for the current configuration.
Ex:
```
{
    "host": "192.168.1.91",
    "filename": "calc.bin",
    "port": 80,
    "method": "http",
    "delay": {
        "enabled": true,
        "duration_m": 0.05,
        "duration_s": 3
    }
}
```

After the script finishes and the configuration is saved, the project can be built.

### Building

The `gen_config.py_` script now has building capabilities!

- An installation of Visual Studio is required (uses msbuild)
- Currently it only supports building RELEASE mode.

Alternatively, feel free to use the UI.

### Compilation Modes

Wally can be compiled on both DEBUG and RELEASE modes. Aditionally, there is a TEST flag on the ``Stage.c`` file that can be used to indicate non https configurations for wininet.

RELEASE mode should be used for most cases.

DEBUG mode is used to facilitate further development / error handling.

#### DLL Mode

To compile Wally as a DLL, first the script ``define_proxy_func.py`` must be ran.
This script essentially renames the exported function from Wally to match the one to be used on the proxied DLL.
```
py.exe .\define_proxy_func.py
[*] Enter the name of the target exported function: Start
[*] DLL template created with exported function: Start
[!] If using TestApp do not forget to update it with: Start
```

