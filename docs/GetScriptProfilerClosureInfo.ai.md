+++
title = "GetScriptProfilerClosureInfo"
api_version = "101051"
category = "General"
+++

# GetScriptProfilerClosureInfo

Retrieves the display name, file name, and line number of a Lua closure identified by the provided record data index.

## Signature

```lua
GetScriptProfilerClosureInfo(*luaindex* _recordDataIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| recordDataIndex | luaindex | The index of the closure record to retrieve information for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the closure. |
| fileName | string | The file name where the closure is defined. |
| fileLineNumber | integer | The line number where the closure is defined. |

## Example

```lua
local name, filename, lineDefined = GetScriptProfilerClosureInfo(recordDataIndex)
