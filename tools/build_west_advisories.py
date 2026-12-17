"""Offline Oregon State Bar opinion supplement, December 16, 2026.

Usage: python3 -I tools/build_west_advisories.py SOURCE STAGE
Supply copyright.html and the individually published PDFs listed below as
YYYY-N.pdf. Retain the exact notice in both generated files. See the Oregon
build notes for scope, omissions and use restrictions. No network activity.
"""
from hashlib import sha256
from html import unescape
from pathlib import Path
import re
import subprocess
import sys

BASE = 'https://www.osbar.org/_docs/ethics/'
COPYRIGHT = 'a5b1bce649852b5b5dcc52e86e268097de2cfaf2ae77e0f6304ccb8dae10d30b'
# Number, SHA-256 (or "-" for unavailable text), document status on the
# public table of contents. Recheck the table and re-review any new edition.
INVENTORY = """\
2005-1|9d1637d1ee7aa19c3e98e0d7bb64873c46feb0cff37f6f6a7894f4271dbce4b4|
2005-2|1a74e58120f5e5cbee14a1100ca1e3bb7cec859fe01506ddb249a5bfcd1ad5ef|Revised 2021
2005-3|71d8e29b663f06e8344d5b521b7d57d919178942c0a3a5acbb6b179aec28ee4e|Revised 2021
2005-4|61a6bd338c57f38083512a0dc29e5b4cd93a97ecc203f16e6a67fd283ac1ad7e|Revised 2024
2005-5|981951864b3457741c06ca9d5f3a4f162467f5ecc2d3760bb9425bee7838904b|
2005-6|cbcc02d34474b8b0a2a4dd5ea26b1b61db183e3e8e1333412fd7a557671e439b|Revised 2026
2005-7|9515467ebf364722215ee07588131ee5d1db0facdae52dc18e80c6901c99f732|Revised 2014
2005-8|7fb08f834f05662b4b51a467e0cd1a5ec6e37b3adc7f90b88c449bdea8dcbe6b|
2005-9|-|Superseded And Replaced By OSB Formal Ethics Op No 2005-143
2005-10|052b05a756c0591aa619f720145bc268ecf39dd98a2e82487f9d4d263e83e19b|Revised 2024
2005-11|e570e769a2b875bb55448fc830001ab8d7d7c77bcc2579cd73e95d481f9a899d|
2005-12|cc941f52b111fd3d6672ae478377328b2993ddd526045b4fc36aad2d4ab8075d|Revised 2015
2005-13|f9194ebdd848ec984c3ddff09f643e14d2d2825bcb707f4cc9d47f87d42c5f28|
2005-14|-|Withdrawn 2026
2005-15|abedadaa624cfc77ed6b101686bf6cd72e720f24bf84548d8d848bb3986c5b62|
2005-16|5c600b8589e2e9a6663a0172ca916251508d0e57c812178e2ba440f9e639c5e2|Revised 2026
2005-17|95ee27d209a632d72e567ab7f14438108f1f7762a2fd5a0b059372590eb96473|
2005-18|4ac7ce3ff5557b3a3283fc569793e744a38b566e9aef567e081125891968a4f8|
2005-19|8aa39f531a17b93a586bd6f70f4257a80c3914188230c278a74dc201e6fd616d|Revised 2026
2005-20|bc5852d6202a26f27b403d02ec4ed5c40c0c5a23dfce766d094082f8efd62d79|
2005-21|ca846de5c6b1c0af4536eb91059865e7400be293b60bec23bd47eb695eab320d|Revised 2026
2005-22|b0cec4e95502b69cea6fffef9a544445b63c4e594458812a7897de083f6d3a92|
2005-23|ce9739b82f5b07c2743dd1b6ba105a93ebe409b2eee7b7770d3f2c74c86d0f87|Revised 2014
2005-24|f0c4b0746a9439ddadaeaea1d137d2cefbb31fa6671fde3a629f837b95954bd4|
2005-25|84f4fc3fdb17f714a9e881197c1026973b3cd9647883a96b860fc591b40623b8|Revised 2026
2005-26|448072bd538ccbb5baa7da455fe0de82004f0d80b9dd592f477f4c4688c661aa|
2005-27|2d4ce026508fa4d3e7d811f88df00a46a77b630b4db47606a72aa3d34c9a3d73|
2005-28|6c6b516c4307839dfbccac0d3f720fa5a89ff58ca794492b4ef0ce46b2385547|Revised 2026
2005-29|a4d9b5c89874146dcc589f957c956b2ba74421704f77dd5c59cadd08723be2e9|Revised 2026
2005-30|035096200b20e1b69703c054993c1d70be8a3453d97c24bf38807011caeb3eb9|Revised 2026
2005-31|e0c974bb406aad6255e55c3283d75083fd1f3ea46460e809ae0d53e5d7b67bf7|Revised 2015
2005-32|82e546fa693c332e83b66de50b626b8dcfa0f8adddfa090976942c77808a398f|
2005-33|e8d58104358af8a081c6284e4a205fbe30a770ee72f29ac994175ee7338687b9|
2005-34|72319d48916aa2c9581d8845456099644f5bb8745f41a840bf5e0921403a7345|
2005-35|953513a1cc4b702bee9f889e9007ff3c23d4ddceab8ecd90af664502d0a85e10|Revised 2018
2005-36|00257b031ef3164dfb81f1956f48b06250dce8d4989a271b37c746940b072ffa|
2005-37|75478bf8b84f4417502a97f64aa11f5fc1c7be1b9b24817fe5beb88e74164600|Revised 2026
2005-38|38870ae448488e0ebcd18222d1fa840a0a60399f525655dafc0b72c4a26a2756|
2005-39|7cf1c21117543835368e965a81e0e60f2cefbb69b52903cc68c0d1ac20137aee|Revised 2014
2005-40|bffba9c30c77db47b805695d10b72dc68f035239dcd527482afc85bb90bc4b9f|Revised 2026
2005-41|5b44dfeab99381eb02646ad7b1737aad0a6ddee8209222d461cd755c3f7b98b7|
2005-42|cb8c7c1a8a705c30f1aa7a4e9b69f84c7722e729283e8f4a7e289f649ab7e647|Revised 2026
2005-43|629b25677bbdd0df88d9a60c96b02e34102bee78cad6901b85a8f11c199e4826|
2005-44|0f5a30aa87a52f824b20fd2d9591c9b408386e8a3277d476a30ecdc1cef556e5|Revised 2026
2005-45|1b71556879c000b20200650bdb2e88acc44ecbaa57f4bea06ce17eac73c5c8af|
2005-46|ed169ea9f577f96e7f3ce3e0244575a0dc4c80d100b7f941d6089998c64299d6|Revised 2026
2005-47|5a6ee7f1ec0b009af2663f026aefa35c2a7bda71cf12e1c91c06ec2a6494a6eb|Revised 2026
2005-48|dd8a00ae418d81332572ce628ff21d099c8cb2c1ecfdaadaebcd780831620c40|Revised 2010
2005-49|-|Withdrawn 2015
2005-50|8ea48a43d0f714657244b10d23ea9dfe2f04319cedea81ce6b86951e765d88a1|Revised 2026
2005-51|6af408cecc2df585dce070d616ead36b0e2d5454c36e642ee13e103660eada6e|Revised 2021
2005-52|78f9e689301ff3862dc21c3800746843ab8145f06b398442ccae2f95ae3ec467|
2005-53|e10e386dcfaeb224b6945018b12c9b6356e3fa73a730dbe658afb92c48511c66|
2005-54|2d2f1865ebc6d7125a95ffd0bc2ba56fdbca4d06b530774c02f088c9e79ff329|
2005-55|09a8cf89247f7166cfce31fda3a54a94887162edf81bace5b46e364ee105a277|Revised 2014
2005-56|5127a731d5ba3ea258a9500d95753bc13fc35f796ab74a4b022c67b43fc31330|
2005-57|b7ae87943d3e8684ed15a8495f1646ef786c2b7f45d066a2e467431f0ea9b24f|
2005-58|52198050fc8da4208503fdbe2655ec6ae2532ba8a382581097daf891cf39c3a4|Revised 2014
2005-59|6dfb7833cb633ccc3c5c2367ce5127b9562de51ebc0ce4b03ca19d9131a37db4|
2005-60|d84095105f681181086ace5799a9707a3cbbbdb33a827e119b053bb24fef30f2|
2005-61|4fa7efbf433ba5602a018c6b9fe59c1c0c8732faca495b73936dd3d1e7d77f92|
2005-62|78da434127a7b50768d9f36f22e0674bf0aeab3caa79938a4a37917b1a28f194|
2005-63|-|Withdrawn 2021; See OSB Formal Ethics Op No 2021-197
2005-64|32359ad35542e2a89e1bafb313111f7d8b4e104f2e1c3b51b0a4b01a868ce153|
2005-65|5da25b3fbdc5eada42b392685e004bdb55ca850ea420344d768e5d22ffc9faf1|Revised 2015
2005-66|78d04286113d90e55361c20efe5edebf9e01ed70470d5437f9d43ec7bdf8a7f1|Revised 2026
2005-67|53b96d73a7c70eac2fa779005c1beb3791a9d06ccb323f73456d06434f5a1824|
2005-68|9fb8bd32a99ebc9d9c8c46bef93a1def0cd9fa60ea388ce5b7aed44cc655902d|Revised 2016
2005-69|79e45d1ceab2eafc51386294ff25242ceb0c44a16656aed73c7b6cd6d89784d2|
2005-70|2962d11476e26a7e768f1bbf42c9ba54d5bb72dbfd3f26b6c9c0cd914681b903|Revised 2024
2005-71|-|Withdrawn
2005-72|56b9759845556469e0f4bb6e1ae29807c90ee2f14c1e37cd54b85632d03b21cb|Revised 2026
2005-73|6ee76540755bd322ca9ed6fe311056798f94c7914fde32fba515519aae94b7df|Revised 2021
2005-74|-|Superseded And Replaced By OSB Formal Ethics Op No 2005-156
2005-75|208540c8c1052a33bb81fc6f540fafae330649d494ec1619fea05b02a6ad0f52|
2005-76|7c185cc3f6fc4a5a9d38c256ec2daf2750a0b03a2b657f944e099273c7fa1452|
2005-77|df37b84e3b00120b75482c2e185dc91908ab8f22299d4c50b04b7c3fcf7ca0c4|Revised 2026
2005-78|60054d6f4707f650c11196cd8926b0aab6357ad320c6990611b650107c82a432|
2005-79|de17fd10c7e1d3f19348b006e51fedabf3db9291f392b43176edabb4d7d2e496|Revised 2018
2005-80|ae230ef959aafbc93850a59bbf13e17a3e3a8fb57ba0fa0ff3dfd0ec083bb6e8|Revised 2026
2005-81|db72fe0976a8fcc22e1cb23664d9dafd304a9519c04468ab56dfe54987d35adb|Revised 2026
2005-82|2be802626dc7b6235745036182a332d8fc1bc91a5627dbb79c94bb24a3585bbf|Revised 2026
2005-83|3c2f363ac7e1803149ff22d3fc9bbdf09e60189ed13cceece8af2084a9823f8a|Revised 2016
2005-84|485336149f9295668549fde91dd64f775bc71d0bfeec404e7c5873666bf3bdb0|
2005-85|4500699ac42e78c852a40495ab229aab350a4278b44803103bbce1f6cf9515d0|
2005-86|8ca7be2552e90fc7b6358642c7d230ecf4eadc0b2a23f17311166b6197b6b3b6|Revised 2026
2005-87|a91e1ced190e645a1b362a574ff8d44dcc272976322128e351c7e153130b1ecb|
2005-88|-|Superseded And Replaced By OSB Formal Ethics Op No 2005-149
2005-89|85195c8003bf786a0e412f18b5c6ccb48a3310d74454953d75803ac002c61c62|Revised 2026
2005-90|1c95e58a72fd957310168c645df289e484c69106d941b2db4f922a019ea34772|
2005-91|7adcdf8f92a1f14f4bba048c4245ae5f75b340030d50ed65a36b62c5ac68ea35|Revised 2026
2005-92|b5487da006d118527657db4631ec5df3078409ee21b1f9c617d4ab7a981773d0|
2005-93|4c443178491a99985f19e98db37b33dd0ff994fd5835c6261ecb4d23cbead978|
2005-94|dce8e57de7590df016d0c5e2dae516fc0af24dccf854422f30b617ce69d8d6ab|Revised 2016
2005-95|606517d5aff2abefaab85dfa4dce5703d85f167a5f337c655695890399a233ac|Revised 2026
2005-96|b66d325aebca2e174292611caa1bfd3dbbb4450135b8300cc4bcf94890d26730|Revised 2026
2005-97|80521ecd82d37b17252b7e6d969453caf37b35444c91b36dddb20ad94ce52359|
2005-98|7f893da2a6e91bb202bd5f65ef12662db6414ff6a1d540714383ee51a6097d5d|
2005-99|-|Superseded and Replaced By OSB Formal Ethics Op No 2005-140
2005-100|-|Withdrawn 2018
2005-101|d44d51d51094394c71190d69be23ace11547d32643d06585092bfd99be1709c8|Revised 2022
2005-102|71923c8b4d89b28bbfbca22ceccee5967058638d951342f2a722e88918c95057|Revised 2026
2005-103|e1f4b2872566b4dd8d0f617d523b8ea9f610b0a35878f842a50b15fc55e15755|Revised 2015
2005-104|988413e3991fad6b65a5bf4ff8065e7b7df015fd8cc30a634ba500dd77b92157|
2005-105|32ad71ef94d83e6b3f0197a1c617f19a7ee17adbe207debcb2ecfa8efc5ac864|
2005-106|55f5f47988f15a789c566119af77faf935f5c9676325fd57fc9e84259fa23317|Revised 2024
2005-107|10ca9126197bd0a0e5e1e152071204f8f078bd43fed4732771ec7c9c23325969|
2005-108|23149925a8cbbbde954f678c2946d1555be094e223ee06563d0c75ff4f631ea1|Revised 2015
2005-109|8f5d326c590b57ec1e11435224556c4587dc7d76247efcd9436f7a7132a422c5|Revised 2015
2005-110|0934565ceca2c769df3a00f059fa3cf8a279dcadd9db5b9c1b02ebead51fc012|Revised 2016
2005-111|fa0d44c39408c9456d5d1f2f25c2e5b72f5f5bfc0ef509bfa9f34730b16b6101|
2005-112|f94236a48251f07c662e409e151dafb5270a66fa8dce715d7e1839c0ecb1ddea|Revised 2021
2005-113|bc3098eb6f788b9a9db6a613bbac2fd8f0742bb658065d432fbbdc915ff32f2c|
2005-114|8b217f5649dd027cc33eacab8f5c488322f1b3ce0318970e35b6ef310fa97133|Revised 2026
2005-115|c6c7220f3924608a9b97a6ac3befa643ba62f49a7d3c60e84c8037e7cf501f70|Revised 2014
2005-116|da5bd1e510adafe1ecd7b28ac8e7098574afd05f8fd8dda97b404074e1344eb8|Revised 2026
2005-117|fa0065f00841b6607b9a56d7d4e33f244fdae7c1fd5d19b93e3ae3716da70aa1|Revised 2014
2005-118|-|Superseded and Replaced By OSB Formal Ethics Op No 2005-132
2005-119|9ddf0d62236f25bb4fbf8f4902ad1d92d2394957b80103a6b7369e6b7f9d4619|Revised 2026
2005-120|b893804d4c65804951a061e870567ed6f50eab5fad35c48adf1b39acc17d1e89|Revised 2026
2005-121|101dabe49e20fec6e20d4aedcdefa3f2e0053ecde2aaefa946c484b12f3401e4|Revised 2026
2005-122|2d2e0283dd532c4a94b210a139d0d3bdca4fa09ecb28454587ae2947cec29bb8|Revised 2026
2005-123|ad896b08e3c3e215da58ae6d8e56aceea102a523567a4e4fb8b0c81e0b1da4b9|Revised 2026
2005-124|96d5a94f5818564b1135dd5aa7cc4d6c49170ea99ded5742f86a2906be9fd962|
2005-125|-|Superseded and Replaced By OSB Formal Ethics Op No 2017-192
2005-126|46331eb20a2394f61a6eeb29049725985a8547078643061b1384841cad146403|Revised 2026
2005-127|-|Withdrawn 2018
2005-128|3656cc13a6f6eb1047c6a492424fc54cbce76bedb739e2c5184f8c1591832aaa|Revised 2026
2005-129|bbe0fdc020c676a41ed529705f9d2e5e18e15dcf9df185cfb29242d1c93b7e43|Revised 2026
2005-130|b6faeafbf9629afe0d47ff523acceda42e5858566d07e1f3fad2d69d3440e176|Revised 2026
2005-131|97575c4c5c068656e16784abfaf479f45c8333aa077286d91ce8963f86b5201c|
2005-132|87f93868ac5636d33fe85d599bcf359b4a504f83b5b6bcb4f58cc4bccb0157b2|
2005-133|cbc234ac30d3816ebef501d481617110692c15db7455f555b8bdd7f344f84069|Revised 2026
2005-134|e9fb3c0b6cf49127957fed80a4f52ac9ec3a43399537d9b546f52416db3123d9|
2005-135|ddf8e29c6e52c3d03c5de94f7879e561dc8c205634a8f7a84c7c334bcb5f00c2|
2005-136|6201f73bedc04b893ade2c85c8bfa526cb5f3879009ff549ec52f2e8a0762b55|Revised 2026
2005-137|d0696df7a6fae664137b02c911cd94dfaf2970abffc1184058b68a75172a167c|
2005-138|33525620ea1bea9be278ee7b14ebfb56f025be0f6f8c361b1aec33fbd618cf81|
2005-139|010ad5dcb147748aa148283cbf3307d663570603972d0256a96066dfcde8b079|
2005-140|8302078eb27da8344fc6d6dbf31939c694ff386bcd2b23a14c8fae1ec13a19dc|
2005-141|a1523df1958acf1a33c721b378ea2cd79f62bbf3181a8853204ec6f92278b835|Revised 2026
2005-142|9344e5db84e4596b23054f07fce3abe2e31090fffa25f8d527c6f0c6962eba4e|Revised 2026
2005-143|f6b1715dfbd8e1ccca6a92584af46e062ed11668d2d6e4e4d6663a9dea61f388|
2005-144|15d15c133de785dc55353c68e66aea4a3fd6c3f786a506d7a9cd65fd409a0be8|Revised 2026
2005-145|92e9ffcf5b97655094131081a98dafaf25e5fbbd9a228b3678317d36e5defeb5|
2005-146|1fb527d6fc3985649b3eb010661b92126143d36459237671727f2a8a0e830560|
2005-147|15e88a93d72dfeafe8fa81308ad4f5742d9345f28f89f7c55feedea7ca947e0b|Revised 2026
2005-148|7a679d421807c21852c1cee35173ab0f31984f071962545eff0cb92a90aee44f|Revised 2026
2005-149|9dbd4069b997d7e71ef9b438953cd5039e2c25ec2427323bcd8769f073fb8589|Revised 2026
2005-150|ea90e9d5557e292ede5dd6be3ce19343d093e06c9f2ba24c9f30de54a5735e90|Revised 2015
2005-151|-|Withdrawn 2026
2005-152|277963e4a425a838e350bee6e41f31b7a51ea06b32040fb4bb86eb9c29ba3d7b|Revised 2026
2005-153|228ce8e75fcffa06727cebd3b146fe21cef71a0492c4bd63675b00ad2db085fe|Revised 2015
2005-154|2daef79a6c1b51d88b800a35ed3e56d0f1dcbc7a0740db89e326cd2e55f4c691|
2005-155|4e09ef9422559c1ea5669246669c2201d53ce1e0a1b861850228e6a827ae59cd|Revised 2026
2005-156|d158e1374e909cfdd68a4e1a84c698684fa900dba43ff526c6ccaffce7f705ea|Revised 2015
2005-157|30ab7e212c9d7ce22ecb3df58a6150e6650924f3dc85ea753aa4269f5398be24|Revised 2026
2005-158|8a999bef27db5e9650c70720d6189d7f029789955403cdc569c455229699ab5a|Revised 2026
2005-159|0d92c6bbf81a23e952cd8e8c1cf393742ddf24d78b023dfcec39f10c8755cb68|
2005-160|5d86078c971b820c04284ac93662a2d51b5a93338d8942aa57fcebecdda80e46|
2005-161|32f9172357b9bcc76bec52dad6e865fd5f83f9ea462a6d9aa6b5cef6ddb71901|Revised 2026
2005-162|c48d78b36d9d158d15fd3a6970a76f95ab30f722604b437956d63af9e7c7725b|
2005-163|7856a3844c7e0afddec395a08a2d38ced3a3988cd7cf15a2e396b763cce9c800|Revised 2026
2005-164|37c4e6e81afd31b7be2761de3a2e21b4f40428692d9e804b10ddd264241955b1|Revised 2026
2005-165|d779e8f0b984fe1fa5578d81aaa650c8ec115eeb4a155af4480df30d964c74cc|
2005-166|4abab7ea3e9bcd01e50e26b3e778f43ceaa34c7ef002b7acd79ec5492cefdd01|Revised 2016
2005-167|6f16c7e97dcc2dc6c1f52eb73c827ff05c68bfd9dce6a685705e4c69346fa831|Revised 2014
2005-168|3efd022f7f87dee147fdcbbb1f86466895e62502d622432b6202052f04f5a202|Revised 2018
2005-169|9db0bb53bd1258d2679c08ebaadf1bca8b1333d5c63b42e4a435778a95849bdb|Revised 2016
2005-170|e5c5a9c48ab83bc25a0d99f51d5fa72d3ae0f781270cf09dc0e140e1e3a9e3a9|Revised 2026
2005-171|-|Withdrawn 2021; See OSB Formal Ethics Op No 2021-197
2005-172|94639cda3fa97ad6b6beb3230c4ec9cc5c431f0739e09f62d219a4e40281c9ff|Revised 2026
2005-173|7c4d3a875cf73e3cef0b90ac1a9fa43aafb02cbbfce74d60f4e9a1503f42e218|
2005-174|055c24e2b24179f5e538c4b80820ca04b05c619f4f677eeec47cb777113b7506|Revised 2026
2005-175|cfd06509fc3c62a737f2152fc08f4128ba4b8443f9aa064c34775311389bc75a|Revised 2021
2006-176|18a89cd8764da842f2d27bbae30f7fd458d54d8313ffd74fea3d6e585007229a|Revised 2026
2007-177|74478e7fa46f10ad53b57bb0d3d03e4da9b755b49e87aa8b904b80ab7cb67c9e|Revised 2026
2007-178|6963ae50e4e2d73b0355087c648589290a406624474a216fc2c9d0a28372f94b|Revised 2026
2007-179|41f9e29fe0f5fb660b212b7187d3e598875d7b8eb9c9de6e9ff5c701045dbab7|Revised 2026
2007-180|-|Withdrawn 2018
2009-181|bfaba72455a7283475f2ace3d0c2cccb8aafe8edf5357bebbecaefc1bcd4f872|Revised 2026
2009-182|e1fa188f8e7bd21e02c9655590c67b33dbfbc81be1938f005161336b5464d905|Revised 2025
2011-183|136c476f9f7b57981cc3b8cdcc5fe4973289cf075c12abbb6fc06dd8712d50f6|Revised 2026
2011-184|dd6afdf7eaebadfd927564df28f62c4b7a571c4da24374061d52d01c714abfbc|
2011-185|bc39e605a37be848f923e2e49843d596c24dc61d5f09c559c9d7b8ba6228125d|
2011-186|23c65ab2964c1b2e2a30f0182019c18927c4c09dc211415ef473574edce70f5d|Revised 2015
2011-187|01fd035356d264078520016894e9ca6d5c1dc0968747a67fb989b33a27fd47cb|Revised 2015
2011-188|4a465ac1c5420272a0bc24d8d6fa02fd0ceffa3f2fc75e83c61098ed63101b7d|Revised 2026
2013-189|e66a89cefb1635a82ec50919313a87acd0c19bc0d16bcb4bcfdd004ba50ac5d7|Revised 2026
2015-190|8f4d0713a4ecf9af38ed6ba941ca97898607bd065699c6e604b82bf70f2be3d2|Revised 2026
2016-191|4afe891167e6c9e3f31e2c16b53f4659966eb61f7f01f9b16ff14dec1ea425b8|
2017-192|8c29663d3d60bf97b5235a6e0da02b385c36f73f41ca15c3ad6224a033b4f151|
2018-193|8b48ca6fb95cc80acff4896fca2679b13834c888bc1d4bc60e5ca709d1ea80a7|
2018-194|1c12d632de1e468a598cdabea6453318e94f6121c933a251cd94ca1062577dc4|Revised 2026
2019-195|853f7171da021cc7b945451c72ea0eb811c612f97046541ffd2822aa494a4351|
2021-196|55fc612733bb8d79e90488df688158c3009b2cc9e402f0ad3c14227e82e6ece6|
2021-197|2595d31e00d73b04001dfba530f18355643f81087bb8be9bb89d8c386e71a81c|
2021-198|7b013b1b3a39ef755a55fbb941758079674171a4e0b049756f37fca7a955cb2d|
2022-199|6cd4324238ea9f8b39deac3970dbe25b6c06468fcaab157b274369e04569e213|
2022-200|bb82644b394a8778ea3dda5ba7e1ca28c02c5ea84439aae26d85bb1430457c5b|
2022-201|2ffb0496182d505df603235d1110c0e6fdee32c0a9f601524372076b15ce8d8d|
2023-202|1fda582c48d9e36032f20832c5142d3a29cb4bde77ce75ed7f75f6603949f579|Revised 2026
2024-203|74cb761657472faa7ac2a69e6e55c510b6c1a3f4630eeb7a41d10f1895c7bf6a|
2024-204|9e51b40225f2f52d52f5d703230d52d63b3ea2d06d2905d05b704d5f2cd8c1cf|
2025-205|c1ba97e60d6bf13402e8feef1793d0bcdbf62f64f569eabca29b3bc3dee6e397|
2025-206|98a6547413366e48ef369395d27752af8940ad50ba4e6bdb26629fe2b0d1ddc1|
2026-207|befdc0ac2712ded6baceb424027e57fb17cc38e403ec4416643fdbd75659a434|
2026-208|c16ec1abef48514bba16d73425846f7827adcf3c784f1545d875dfd35bcd4abc|
2026-209|352d06fb55fffb92c31004f41804030b7baa1e3fcad68a71e7893cfa3a4c500d|
"""


def verify(path, digest):
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f'Check edition and terms before replacing {path.name}')


def extract_notice(path):
    verify(path, COPYRIGHT)
    original = path.read_bytes().decode('latin1')
    raw = original.split('<h2>Oregon State Bar</h2>', 1)[1].split('<h2>&nbsp;', 1)[0]
    # The page appends the current year in the browser. Do not execute JS.
    raw = re.sub(r'<script>[^<]+</script>', '-2026', raw)
    raw = re.sub(r'(?i)<(?:br\s*/?|p|li)>', '\u2028', raw)
    lines = unescape(re.sub(r'<[^>]+>', '', raw)).split('\u2028')
    lines = [' '.join(line.split()) for line in lines if line.strip()]
    assert len(lines) == 16 and 'Copyright ©1997-2026' in lines
    return '### Oregon State Bar\n\n' + '\n\n'.join(lines)


def read_opinion(path, number, digest, status):
    verify(path, digest)
    raw = subprocess.check_output(['pdftotext', '-layout', str(path), '-'], encoding='utf-8')
    if number == '2024-204':
        # Visually verified against the hash-pinned PDF, page 5 n.16,
        # then checked against Tesseract. Repair this one text-layer error.
        broken = 'OSLQLRQ\x03 FRQFOXGHG\x0f\u0bd7\xb3'
        raw = raw.replace(broken, 'Opinion concluded, “', 1)
        lead = 'A 2017 ABA Formal Ethics Opinion concluded, “information is'
        if raw.split('\f')[4].count(lead) != 1:
            raise ValueError('Recheck the opening of footnote 16 in 2024-204')
    if re.search(r'[\x00-\x08\x0b\x0e-\x1f\ufffd]', raw):
        raise ValueError('Check text layer for ' + number)
    pages = raw.removesuffix('\f').split('\f')
    lines = pages[0].strip().splitlines()
    if not re.search(r'FORMAL OPINION(?: NO\.?)? +' + re.escape(number) + r'\b', lines[0], re.I):
        raise ValueError('Check identifier for ' + number)
    # 2005-110 retains its 2005 approval. Revision appears in its footer.
    if number == '2005-110' and status == 'Revised 2016':
        if '2016 Revision' not in raw:
            raise ValueError('Review 2005-110 revision marker')
    elif status and status.upper() not in ' '.join(lines[:4]).upper():
        raise ValueError('Check revision for ' + number)
    title = []
    for line in lines[1:]:
        line = line.strip()
        if re.match(r'^(?:facts?|hypothetical|question|situation|scenario|issue:|background|introduction)\b', line, re.I) or (not line and title):
            break
        if line and not line.startswith('['):
            title.append(line)
    topic = ' '.join(title)
    if not topic or '|' in topic:
        raise ValueError('Check title for ' + number)
    flat = ' '.join(raw.split())
    dates = re.findall(r'Approved by (?:the )?Board of Governors, ([A-Za-z]+ \d{4})', flat, re.I)
    date = ', '.join(dates) or 'Check PDF'
    rules = sorted(set(re.findall(r'\b(?:Oregon |OR )?RPC (\d\.\d+(?:-\d+)?)\b', flat)))
    cited = ', '.join(rules) or 'Check PDF'
    parts = []
    for n, page in enumerate(pages, 1):
        body = '\n'.join(' '.join(line.split()) for line in page.strip().splitlines())
        if not body:
            body = '*No text extracted on this page. Check the PDF.*'
        parts.append(f'**PDF page {n}**\n\n' + body)
    return topic, date, cited, '\n\n'.join(parts), len(pages)


def build(src, dest):
    notice = extract_notice(src / 'copyright.html')
    use = """**Oregon State Bar materials. Informational, noncommercial use only.**
Keep the entire [copyright notice](https://www.osbar.org/copyright.html) below with every copy or excerpt. The project’s software licence grants no additional rights in these materials. Obtain separate authorization for other uses, including commercial use. No rights to third-party material are granted.

Source: [Oregon State Bar public table of contents](https://www.osbar.org/ethics/toc.html) and individually linked OSB documents. December 16, 2026 snapshot. Check the PDF and subsequent developments before quotation or reliance. Under [Oregon RPC 8.6](rpc.md) distinguish advisory guidance from binding authority and consider good-faith compliance and mitigation."""
    intro = use + '\n\n' + notice + '\n\n---\n\n'
    index = ['# Oregon formal ethics opinions · index\n\n' + intro + """[Available texts](opinions-full.md) appear in catalog order. Approval month and year come from the PDF, where identified. Rule references are search leads extracted from explicit RPC citations and may include comparisons or former rules. Check the full context. Absence of a status flag gives no assurance of present validity. See the final table for excluded identifiers.

| Opinion | Subject | Approval | Directory note | RPC search leads | Source |
|---|---|---|---|---|---|"""]
    excluded = ['\n## Archived records and omitted texts\n\n| Opinion | Reason | Source |', '|---|---|---|']
    full = ['# Oregon formal ethics opinions · texts\n\n' + intro + """Use the [index](opinions-index.md) to check status and scope. The PDF text layer was extracted with Poppler. A text extraction error in the opening of footnote 16 on page 5 of 2024-204 was corrected by visual comparison with the PDF and an OCR check. Page labels count PDF pages including blanks. Spacing, symbols, footnotes, comments and line-end hyphens require comparison against the originals. Separate the Board opinion from any publisher reading suggestions."""]
    pages = 0
    for seq, row in enumerate(INVENTORY.splitlines(), 1):
        number, digest, status = row.split('|')
        if int(number.split('-')[1]) != seq:
            raise ValueError('Missing or unordered entry')
        pdf = f'[PDF]({BASE}{number}.pdf)'
        if digest == '-':
            excluded.append(f'| {number} | {status} | {pdf} |')
            continue
        topic, date, rules, body, count = read_opinion(src / f'{number}.pdf', number, digest, status)
        pages += count
        index.append(f'| {number} | {topic} | {date} | {status or "—"} | {rules} | {pdf} |')
        full.append(f'## OSB Formal Opinion {number}\n\n{pdf} · SHA-256 `{digest}`\n\n' + body)
    if len(INVENTORY.splitlines()) != 209:
        raise ValueError('Recheck dated table of contents')
    dest.mkdir(parents=True, exist_ok=False)
    (dest / 'opinions-index.md').write_text('\n'.join(index + excluded) + '\n', encoding='utf-8')
    (dest / 'opinions-full.md').write_text('\n\n'.join(full) + '\n', encoding='utf-8')
    print(f'{len(full) - 1} documents, {pages} pages, {len(excluded) - 2} pointer records')


if __name__ == '__main__':
    build(Path(sys.argv[1]), Path(sys.argv[2]))
