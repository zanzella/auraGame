# UE5 version pin and Windows 11 install requirements (as of 2026-12-29)

task: new PC C++ UE5 project, first-phase engine install and version pinning
agent: retriever-web
tags: unreal-engine, ue5, visual-studio, msvc, mcp, hardware, install-size

## Answer
- Latest stable: UE 5.9, announced by Epic on 2026-12-10 (forum). No 5.9 hotfix notes found; 5.9.1 is only named as a planned fix. Latest 5.8 hotfix: 5.8.4 (2026-10-20). UE6 not mentioned in any source checked.
- Toolchain: VS 2026 (18.x) is Epic's recommended IDE for 5.9. MSVC 14.50 is the recommended toolset. Windows SDK 10.0.26100 is the default. .NET 10 is listed for VS 2026. VS 2026 with MSVC 14.50 is supported. 14.51 is explicitly not supported. 14.52 appears in no Epic page I read, so it is unconfirmed. 14.44 is only the documented minimum, not needed if 14.50 is installed.
- Local PC gap: 14.50.35717 is older than the 14.50.35723 build Epic's setup page recommends. Update the v14.50 LTSC toolset from the VS installer.
- Hardware: Epic's 5.9 page recommends 32 GB RAM, so 16 GB is below spec. RTX 3060 meets the 8 GB+ VRAM and the Lumen GPU list (NVIDIA RTX-2000 or newer). i5-12600K meets the quad-core 2.5 GHz+ CPU line.
- Install size: NOT CONFIRMED from Epic. Forum data only (see Findings).
- MCP: "Unreal MCP" first shipped in UE 5.8. Status is Experimental. Epic's 5.9 notes label MCP toolsets Experimental.

## Findings
(a) Versions
- 5.9 release: Epic forum announcement dated 2026-12-10 (headline: Unreal MCP, Unreal Assistant, web export, all Experimental). Wikipedia infobox also gives Dec 10. A GamingOnLinux article is dated Dec 11 (EULA coverage). A Wccftech article calls 5.9 "Preview 2"; Epic's own wording does not.
- 5.8 release: forum announcement dated 2026-06-17. One release-history site says June 23 (conflict, not resolved).
- 5.8.3: 2026-09-22. 5.8.4: 2026-10-20 (forum, Flak). A 5.8.5 was not found.
- 5.7.4 (2026-03-10) and 5.7.3 (2026-02-10) are on the forum, not verified.

(b) Visual Studio / toolchain (Epic "Setting Up Visual Studio" page, labelled 5.9 docs, no date)
- 5.9: VS 2022 17.14+ and VS 2026 18.0+ (recommended). MSVC min 14.44.35211, recommended 14.50.35723+. Windows SDK min 10.0.22621.0, recommended 10.0.26100+. .NET 10.0 for VS 2026. LLVM 20.1.8 recommended. VS 2026 18.10+ should add the v14.50 LTSC toolset.
- 5.8: VS 2022 17.14+ and VS 2026 18.0+ (VS 2022 needed for Nintendo and AGDE below v26.1.102). Toolchain row is shared across versions.
- 5.9 release notes page: recommended VS 2026, MSVC 14.50, SDK 10.0.26100.0. Minimum VS 2022 17.14, MSVC 14.38, SDK 10.0.22621.0. Engine build IDE: VS 2022 17.14, 14.44.35211, SDK 10.0.22621.0.
- 5.8 release notes page fetched only the title. 5.8's own MSVC/SDK block: NOT CONFIRMED beyond the shared setup table.
- .NET SDK 11.0.101 on the PC: Epic lists .NET 10 only. Not contradicted, not confirmed.

(c) Install size (NOT CONFIRMED by Epic)
- Forum: 5.8.1 download zip 39 GB; extraction failed on a 120 GB drive. Another user reports Launcher default install 55 GiB (date unknown).
- Forum: install-time temp space may reach 120-130 GB (unverified). Editor symbols and mobile platform tools add roughly 5-10 GB (forum).
- Optional components can be deselected in the Launcher and added later.
- Implication: 99 GB free is tight for a 5.9 install. Check the Launcher's own size first.
- Project DDC and Intermediate sizes: NOT FOUND.

(d) Hardware (Epic 5.9 hardware page)
- Recommended: Windows 11, quad-core 2.5 GHz+, 32 GB RAM, DX12 GPU, 8 GB+ VRAM.
- Lumen: Windows 10 build 1909.1350+, DX12, SM6 on, NVIDIA RTX-2000 or newer.
- Nanite and VSM: DX12 SM6.6 atomics, or Vulkan with VK_KHR_shader_atomic_int64.
- Memory-reduction settings (Lumen, Nanite, VSM, scalability): NOT FOUND in Epic docs. Not verified.

(e) MCP
- 5.8 announcement: "new MCP plugin" connects LLMs to Unreal. No status label.
- Setup (Epic GitHub skills repo, setup.md): ModelContextProtocol = server/transport. AllToolsets = tools. With only ModelContextProtocol the server starts but exposes no tools. Default stopped. Endpoint 127.0.0.1:8000/mcp. Start via ModelContextProtocol.StartServer, bAutoStartServer, or -ModelContextProtocolStartServer. Two editors cannot share port 8000.
- 5.9 notes: Unreal Insights MCP (Experimental), Production Toolsets for Unreal MCP (Experimental), MCP Client Toolset plugin (Experimental).
- Community 5.7 port (forum, 2026-12-20): not official. No streamed progress; RunPCGInstantGraph and GetNodeDataView unavailable.
- Auth, single game thread, one-agent-per-editor: from third-party blogs only, not Epic.

## Dead ends
- Epic 5.8 release-notes URL returned only the title text.
- Epic hardware page has no Windows SDK, .NET, or disk-space content.
- No official Epic install-size figure for 5.8 or 5.9.
- No 5.9.1 release notes, no UE6 mention found.
- Wikipedia and third-party hotfix listings treated as secondary only.

sources:
- https://forums.unrealengine.com/t/unreal-engine-5-9-released/2880274 (fetched 2026-12-29)
- https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-engine-5-9-release-notes (fetched 2026-12-29)
- https://dev.epicgames.com/documentation/en-us/unreal-engine/setting-up-visual-studio-development-environment-for-cplusplus-projects-in-unreal-engine (fetched 2026-12-29)
- https://dev.epicgames.com/documentation/en-us/unreal-engine/hardware-and-software-specifications-for-unreal-engine (fetched 2026-12-29)
- https://forums.unrealengine.com/t/unreal-engine-5-8-released/2729274 (fetched 2026-12-29)
- https://forums.unrealengine.com/t/5-8-3-hotfix-released/2833315 (fetched 2026-12-29)
- https://forums.unrealengine.com/t/5-8-4-hotfix-released/2842775 (fetched 2026-12-29)
- https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin/blob/main/skills/unreal-mcp/references/setup.md (fetched 2026-12-29)
- https://forums.unrealengine.com/t/unreal-mcp-for-ue-5-7/2885444 (fetched 2026-12-29)
- https://forums.unrealengine.com/t/storage-required-to-install-unreal-engine-5-8-1/2740177 (search snippet only, 2026-12-29)
- https://en.wikipedia.org/wiki/Unreal_Engine_5 (search snippet only, 2026-12-29)
