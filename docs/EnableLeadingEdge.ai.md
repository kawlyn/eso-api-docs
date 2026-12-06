+++
title = "EnableLeadingEdge"
api_version = "101051"
category = "General"
+++

# EnableLeadingEdge

Enables or disables the leading edge visual effect on a control.

## Signature

```lua
EnableLeadingEdge(*bool* _enabled_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| enabled | bool | Determines whether the leading edge is enabled. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
digPowerBar1:EnableLeadingEdge(hasLeadingEdgeOnBar1)
digPowerBar1:GetNamedChild("Gloss"):EnableLeadingEdge(hasLeadingEdgeOnBar1)
