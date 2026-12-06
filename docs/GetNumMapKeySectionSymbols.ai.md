+++
title = "GetNumMapKeySectionSymbols"
api_version = "101051"
category = "General"
+++

# GetNumMapKeySectionSymbols

Returns the number of symbols in a specific map key section.

## Signature

```lua
GetNumMapKeySectionSymbols(*luaindex* _sectionIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| sectionIndex | luaindex | The index of the map key section. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numSymbols | integer | The number of symbols in the specified section. |

## Example

```lua
local sectionIndex = 1
for symbolIndex = 1, GetNumMapKeySectionSymbols(sectionIndex) do
    local symbol = self.symbolPool:AcquireObject()
    symbol:SetDimensions(params.SYMBOL_SIZE, params.SYMBOL_SIZE)
    local name, icon, tooltip = GetMapKeySectionSymbolInfo(sectionIndex, symbolIndex)
    symbol:SetTexture(icon)
end
