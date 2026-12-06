+++
title = "WasTruncated"
api_version = "101051"
category = "General"
+++

# WasTruncated

Checks whether the text of a control has been truncated due to size constraints.

## Signature

```lua
WasTruncated()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| wasTruncated | bool | `true` if the text was truncated, otherwise `false`. |

## Example

```lua
if control:WasTruncated() then
    InitializeTooltip(InformationTooltip, control, RIGHT, -10)
    SetTooltipText(InformationTooltip, control:GetText())
end
