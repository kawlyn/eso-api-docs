+++
title = "GetDiggingAntiquityHasNewLoreEntryToShow"
api_version = "101051"
category = "General"
+++

# GetDiggingAntiquityHasNewLoreEntryToShow

Checks if a new lore entry is available to show for an antiquity digging result.

## Signature

```lua
GetDiggingAntiquityHasNewLoreEntryToShow()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasNewLoreEntryToShow | bool | Returns true if a new lore entry is available to show. |

## Example

```lua
if GetDiggingAntiquityHasNewLoreEntryToShow() then
    self:AcquireAndLayoutLoreDocumentControl()
    self.showLore = true
else
    self.showLore = false
end
