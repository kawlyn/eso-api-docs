+++
title = "GetScriptProfilerGarbageCollectionInfo"
api_version = "101051"
category = "General"
+++

# GetScriptProfilerGarbageCollectionInfo

Retrieves the type of garbage collection event associated with a specific record index.

## Signature

```lua
GetScriptProfilerGarbageCollectionInfo(*luaindex* _recordDataIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| recordDataIndex | luaindex | Index of the garbage collection record. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| GarbageCollectionType | ScriptProfilerGarbageCollectionType | The type of garbage collection event. |

## Example

```lua
local gcType = GetScriptProfilerGarbageCollectionInfo(recordDataIndex)
