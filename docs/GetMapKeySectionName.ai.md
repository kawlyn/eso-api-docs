+++
title = "GetMapKeySectionName"
api_version = "101051"
category = "General"
+++

# GetMapKeySectionName

Retrieves the name of a specific section from the map key.

## Signature

```lua
GetMapKeySectionName(*luaindex* _sectionIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| sectionIndex | luaindex | The index of the map key section. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| sectionName | string | The name of the specified map key section. |

## Example

```lua
local sectionIndex = 1
local sectionName = GetMapKeySectionName(sectionIndex)
print(sectionName)
