+++
title = "GenerateMasterWritBaseText"
api_version = "101051"
category = "General"
+++

# GenerateMasterWritBaseText

Returns the base text description for a master writ tooltip based on the provided item link.

## Signature

```lua
GenerateMasterWritBaseText(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link for the master writ. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The base text description for the master writ tooltip. |

## Example

```lua
local writDescription = self:AcquireSection(self:GetStyle("bodySection"))
writDescription:AddLine(GenerateMasterWritBaseText(itemLink), self:GetStyle("bodyDescription"))
