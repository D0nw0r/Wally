#pragma once
#include <Windows.h>


#ifndef HELLHALL_H
#define HELLHALL_H



typedef struct _NT_SYSCALL
{
    DWORD dwSSn;                    // syscall number
    DWORD dwSyscallHash;            // syscall hash value
    PVOID pSyscallAddress;          // syscall address
    PVOID pSyscallInstAddress;      // address of a random 'syscall' instruction in ntdll

}NT_SYSCALL, * PNT_SYSCALL;

// a structure to keep the used sycalls
typedef struct _NTAPI_FUNC
{
    NT_SYSCALL	NtAllocateVirtualMemory;
    NT_SYSCALL	NtProtectVirtualMemory;
    NT_SYSCALL	NtCreateThreadEx;
    NT_SYSCALL	NtWaitForSingleObject;
    NT_SYSCALL	NtQueueApcThread;
    NT_SYSCALL	NtOpenSection;
    NT_SYSCALL	NtMapViewOfSection;
    NT_SYSCALL	NtUnmapViewOfSection;
    NT_SYSCALL	NtClose;
    NT_SYSCALL NtDelayExecution;
    BOOL isInit;

}NTAPI_FUNC, * PNTAPI_FUNC;

UINT32 CRC32BA(IN LPCSTR String);



// from 'HellsHall.c'
BOOL FetchNtSyscall(IN DWORD dwSysHash, OUT PNT_SYSCALL pNtSys);

// from 'HellsAsm.asm'
extern VOID SetSSn(IN DWORD dwSSn, IN PVOID pSyscallInstAddress);
extern RunSyscall();


//  a macro to make calling 'SetSSn' easier
#define SET_SYSCALL(NtSys)(SetSSn((DWORD)NtSys.dwSSn,(PVOID)NtSys.pSyscallInstAddress))


#endif // !HELLHALL_H







