#include <Windows.h>
#include <iostream>



/// <summary>
///	This application examplifies a usage for Wally as a SideLoadable DLL with a LOLBAS.
/// In this example, the executable loads the Wally DLL and then executes the Start function.
/// This function can be any function that is exported from a legitimate DLL.
/// </summary>

typedef void (*ExampleFunction)();

int main() {

	HMODULE wallyDll = LoadLibraryA("Wally-dll.dll");
	if (!wallyDll) {
		std::cout << "Dll loading failed with err: " << GetLastError() << std::endl;
		return -1;
	}

	ExampleFunction dependency = (ExampleFunction)GetProcAddress(wallyDll, "Start");
	if (!dependency) {
		std::cout << "Failed to find function\n" << std::endl;
		FreeLibrary(wallyDll);
		return 1;
	}

	// running Start()
	dependency();

	FreeLibrary(wallyDll);

	return 0;
	
}