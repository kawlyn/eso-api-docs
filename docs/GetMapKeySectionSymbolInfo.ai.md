+++
title = "GetMapKeySectionSymbolInfo"
api_version = "101051"
category = "General"
+++

# GetMapKeySectionSymbolInfo

Retrieves the name, icon, and tooltip for a specific symbol within a map key section.

## Signature

```lua
GetMapKeySectionSymbolInfo(*luaindex* _sectionIndex_, *luaindex* _symbolIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| sectionIndex | luaindex | The index of the map key section. |
| symbolIndex | luaindex | The index of the symbol within the section. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the symbol. |
| icon | textureName | The texture name for the symbol. |
| tooltip | string | The tooltip text for the symbol. |

## Example

```lua
local sectionIndex = 1
local symbolIndex = 1
local name, icon, tooltip = GetMapKeySectionSymbolInfo(sectionIndex, symbolIndex)
print("Symbol Name:", name)
print("Icon:", icon)
print("Tooltip:", tooltip)
