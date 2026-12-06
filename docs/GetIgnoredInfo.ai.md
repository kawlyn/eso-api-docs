+++
title = "GetIgnoredInfo"
api_version = "101051"
category = "General"
+++

# GetIgnoredInfo

Retrieves the display name and note for an ignored player at a specific index.

## Signature

```lua
GetIgnoredInfo(index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the ignored player in the list. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the ignored player. |
| note | string | The note associated with the ignored player. |

## Example

```lua
local curDisplayName, note = GetIgnoredInfo(i)
