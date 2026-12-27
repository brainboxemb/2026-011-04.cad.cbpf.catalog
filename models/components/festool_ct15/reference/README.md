# CT 15 reference source

The maintainer provided `festool_ct15_mount_cad_v01.zip` and photographs of the removed upper housing on 2026-12-27. The ZIP is 7350 bytes, SHA-256 `6ffa27489b63010a4c4c93727670fb31b37ca8b519c03b9b2b893fc22f67bee9`. Its README explicitly states that the dimensions are provisional and based on photographs. The archive is the design input, not a manufacturer drawing.

The original `config.scad` specifies the frame, lid, carrying handle and separate latch. The initial CBPF model used those nominal dimensions. The next revision refines the lid width, handle opening, continuous grip and latch location from the supplied top photograph. See the [verification specification](../verify/verification.md) for known simplifications and physical measurements needed. The source photographs show an open underside and curved grip. The current frame is open, but the underside tool holders and actual grip section are not modeled. The third-party photographs have not been republished.

The [original ZIP](festool_ct15_mount_cad_v01.zip) is retained unchanged; Git blob `138cc512103b99baf338a90b2f261a06ec2ee34a` matches the local archive.

Additional marketplace photos supplied by the maintainer (`foto_01.webp`, `foto_02.webp`, `foto_03.webp`) show the two elastic strands and their routing. The photos are used for visual reference only and are not republished. See the [cord interface specification](../verify/verification.md#hose-retaining-cord-interface).
